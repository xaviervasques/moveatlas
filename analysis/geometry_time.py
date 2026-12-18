"""Two validation analyses added in v6 (internal review item M8).

1. Segment-length consistency of three-dimensional pose. A thigh is a rigid
   segment, so its length should not change within a record, and the left and
   right thighs of one person should be nearly equal. For every 3D record in the
   pose manifest (first 20,000 frames, frames where the four hip and knee joints
   are valid), two quantities are measured, and compared with bands fixed here
   before the results were read:
     cv     within-record coefficient of variation of thigh length, mean of the
            two sides; pass <= 0.10 (a joint centre estimated within a tenth of
            the segment length)
     lr     median over frames of left thigh length / right thigh length;
            pass 0.90 to 1.10
   Unlike the thigh-to-torso ratio of the unit screen, neither quantity depends
   on where a marker set places the pelvis or the neck.
   Output: results/geometry/pose/<dataset>.csv, one row per record.

2. Time alignment of co-recorded families. A subject and task recorded in two
   families should last the same time in both. For every (subject_ns, task) key
   held by exactly one record in each of two families, the durations
   (n_frames / fps) are compared; agreement is |difference| <= max(1 s, 2% of
   the longer record), a band fixed here before the results were read.
   Output: results/geometry/time_alignment.csv, one row per pair.

Summary: results/numbers_v6.json (keys geometry.* and time.*), merged with the keys
other scripts write. Usage: python geometry_time.py [pose|time|summary]"""
import csv
import json
import os
import sys
import zipfile

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
from moveatlas.datasets.generic import modality_of  # noqa: E402

CV_MAX, LR_LO, LR_HI = 0.10, 0.90, 1.10
FIXED_LENGTH = {"amass", "care_pd", "motion_x", "style100", "ceti_age_kinematics"}
TOL_S, TOL_REL = 1.0, 0.02
HIP_L, HIP_R, KNEE_L, KNEE_R = 9, 10, 11, 12  # 15-joint skeleton (s_pose uses the same indices)
FIELDS = ["dataset", "container", "record", "subject_ns", "n_frames_used", "cv", "lr", "verdict", "note"]


def measure(zf, pre, m):
    xy, _ = c.npy_head(zf, c.member(pre, m, "coords"), 20000)
    jmn = c.member(pre, m, "joint_mask")
    jm = c.load_small(zf, jmn).astype(bool) if jmn else np.ones(15, bool)
    need = [HIP_L, HIP_R, KNEE_L, KNEE_R]
    if xy.ndim != 3 or xy.shape[1] < 15 or not jm[need].all():
        return 0, np.nan, np.nan, "joints_absent"
    xy = xy.astype(np.float64)
    good = np.isfinite(xy[:, need]).all(axis=(1, 2))
    vmn = c.member(pre, m, "valid_mask")
    if vmn:
        vm, _ = c.npy_head(zf, vmn, 20000)
        vm = np.asarray(vm).astype(bool)
        if vm.ndim == 2:
            good &= vm[:, need].all(axis=1)
        elif vm.ndim == 1:
            good &= vm
    p = xy[good]
    if len(p) < 3:
        return len(p), np.nan, np.nan, "no_valid_frames"
    left = np.linalg.norm(p[:, KNEE_L] - p[:, HIP_L], axis=1)
    right = np.linalg.norm(p[:, KNEE_R] - p[:, HIP_R], axis=1)
    ok = (left > 1e-9) & (right > 1e-9)
    if ok.sum() < 3:
        return int(ok.sum()), np.nan, np.nan, "degenerate"
    left, right = left[ok], right[ok]
    cv = float(0.5 * (left.std() / left.mean() + right.std() / right.mean()))
    lr = float(np.median(left / right))
    verdict = "pass" if (cv <= CV_MAX and LR_LO <= lr <= LR_HI) else "out_of_band"
    return int(ok.sum()), cv, lr, verdict


def run_pose():
    dem = pd.read_csv(c.up("demographics_public.csv"))
    reg = c.registry().set_index("id")
    man = pd.read_csv(c.rp(c.MANIFESTS["pose"]), usecols=["subject_ns", "dim"], low_memory=False)
    in_manifest = set(man.subject_ns)
    for ds in dem.dataset_id:
        fams = str(dem.set_index("dataset_id").loc[ds, "canonical_families"]).split("|")
        if "pose" not in fams:
            continue
        dest = c.out("geometry", "pose", ds + ".csv")
        if os.path.exists(dest + ".complete"):
            continue
        with open(dest, "w", newline="") as fo:
            w = csv.writer(fo)
            w.writerow(FIELDS)
            for cpath, hint in c.containers(reg.loc[ds, "path"]):
                if hint not in ("pose", None):
                    continue
                rel = os.path.relpath(cpath, c.REPO)
                try:
                    metas = c.record_metas(cpath)
                except Exception as e:  # noqa: BLE001 - recorded as a row
                    w.writerow([ds, rel, "", "", 0, "", "", "unreadable", repr(e)[:80]])
                    continue
                zf = None
                for pre, m in metas:
                    if modality_of(m, hint) != "pose" or m.get("subject_ns") not in in_manifest:
                        continue
                    if int(m.get("dim") or 0) != 3:
                        continue
                    if zf is None:
                        zf = zipfile.ZipFile(cpath)
                    try:
                        n, cv, lr, verdict = measure(zf, pre, m)
                        note = ""
                    except Exception as e:  # noqa: BLE001 - recorded as a row
                        n, cv, lr, verdict, note = 0, np.nan, np.nan, "error", repr(e)[:80]
                    w.writerow([ds, rel, pre.strip("/"), m.get("subject_ns"), n, cv, lr, verdict, note])
                if zf is not None:
                    zf.close()
        open(dest + ".complete", "w").write("ok\n")
        print(ds, "done", flush=True)


def run_time():
    keyname = {"pose": "take"}
    frames = []
    for fam, path in c.MANIFESTS.items():
        if fam == "silhouette":
            continue  # silhouette records are keyed by cohort and sequence, not by task
        df = pd.read_csv(c.rp(path), low_memory=False)
        df = df.rename(columns={keyname.get(fam, "task"): "task"})
        df = df[["source", "subject_ns", "task", "fps", "n_frames"]].copy()
        df["family"] = fam
        df["dur"] = pd.to_numeric(df.n_frames, errors="coerce") / pd.to_numeric(df.fps, errors="coerce")
        frames.append(df)
    allr = pd.concat(frames, ignore_index=True)
    allr = allr[allr.task.notna() & allr.dur.notna() & np.isfinite(allr.dur) & (allr.dur > 0)]
    counts = allr.groupby(["subject_ns", "task", "family"]).size()
    uniq = counts[counts == 1].reset_index()[["subject_ns", "task", "family"]]
    allr = allr.merge(uniq, on=["subject_ns", "task", "family"])
    rows = []
    for (s, t), g in allr.groupby(["subject_ns", "task"]):
        if g.family.nunique() < 2:
            continue
        g = g.sort_values("family")
        recs = list(g.itertuples())
        for i in range(len(recs)):
            for j in range(i + 1, len(recs)):
                a, b = recs[i], recs[j]
                diff = abs(a.dur - b.dur)
                agree = diff <= max(TOL_S, TOL_REL * max(a.dur, b.dur))
                rows.append([a.source, b.source, s, t, a.family, b.family, round(a.dur, 3), round(b.dur, 3),
                             round(diff, 3), "agree" if agree else "differ"])
    with open(c.out("geometry", "time_alignment.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["source_a", "source_b", "subject_ns", "task", "family_a", "family_b", "dur_a_s", "dur_b_s",
                    "abs_diff_s", "verdict"])
        w.writerows(rows)
    print("pairs", len(rows))


def summary():
    p = c.out("numbers_v6.json")
    num = json.load(open(p)) if os.path.exists(p) else {}
    gdir = c.out("geometry", "pose", "x")[:-1]
    parts = [pd.read_csv(os.path.join(gdir, f)) for f in sorted(os.listdir(gdir)) if f.endswith(".csv")]
    g = pd.concat(parts, ignore_index=True)
    meas = g[g.verdict.isin(["pass", "out_of_band"])]
    by = meas.groupby("dataset")
    num["geometry"] = {
        "records_3d": int(len(g)), "measured": int(len(meas)),
        "not_measured": {k: int(v) for k, v in g[~g.verdict.isin(["pass", "out_of_band"])].verdict.value_counts().items()},
        "pass": int((meas.verdict == "pass").sum()), "out_of_band": int((meas.verdict == "out_of_band").sum()),
        "pass_pct": round(100 * (meas.verdict == "pass").mean(), 1),
        "cv_median": round(float(meas.cv.median()), 4), "lr_median": round(float(meas.lr.median()), 4),
        "cv_over": int((meas.cv > CV_MAX).sum()), "lr_out": int(((meas.lr < LR_LO) | (meas.lr > LR_HI)).sum()),
        "datasets": int(meas.dataset.nunique()),
        "per_dataset": {d: {"n": int(len(x)), "pass_pct": round(100 * (x.verdict == "pass").mean(), 1),
                            "cv_median": round(float(x.cv.median()), 4), "lr_median": round(float(x.lr.median()), 4)}
                        for d, x in by},
        "bands": {"cv_max": CV_MAX, "lr": [LR_LO, LR_HI]},
    }
    # sources whose skeleton has fixed segment lengths by construction (body-model parameters, BVH forward
    # kinematics, an inertial motion-capture body model): their thigh length cannot vary, so they pass
    # trivially and are reported apart
    fixed = sorted(d for d in FIXED_LENGTH if d in num["geometry"]["per_dataset"])
    free = meas[~meas.dataset.isin(fixed)]
    num["geometry"]["fixed_length_sources"] = fixed
    num["geometry"]["fixed_length_n"] = len(fixed)
    num["geometry"]["fixed_length_records"] = int(meas.dataset.isin(fixed).sum())
    num["geometry"]["free"] = {"records": int(len(free)), "datasets": int(free.dataset.nunique()),
                               "pass": int((free.verdict == "pass").sum()),
                               "pass_pct": round(100 * (free.verdict == "pass").mean(), 1),
                               "cv_median": round(float(free.cv.median()), 4),
                               "lr_median": round(float(free.lr.median()), 4)}
    nn = free[free.dataset != "ntu_rgbd"]
    num["geometry"]["free_without_ntu"] = {"records": int(len(nn)), "datasets": int(nn.dataset.nunique()),
                                           "pass_pct": round(100 * (nn.verdict == "pass").mean(), 1),
                                           "out_of_band": int((nn.verdict == "out_of_band").sum())}
    t = pd.read_csv(c.out("geometry", "time_alignment.csv"))
    t["pair"] = t.family_a + "-" + t.family_b
    num["time"] = {
        "pairs": int(len(t)), "agree": int((t.verdict == "agree").sum()),
        "agree_pct": round(100 * (t.verdict == "agree").mean(), 1) if len(t) else None,
        "subjects": int(t.subject_ns.nunique()), "datasets": sorted(set(t.source_a) | set(t.source_b)),
        "abs_diff_median_s": round(float(t.abs_diff_s.median()), 3) if len(t) else None,
        "by_pair": {k: {"n": int(len(x)), "agree": int((x.verdict == "agree").sum())} for k, x in t.groupby("pair")},
        "by_source": {k: {"n": int(len(x)), "agree": int((x.verdict == "agree").sum())}
                      for k, x in t.groupby("source_a")},
        "tolerance": {"seconds": TOL_S, "relative": TOL_REL},
        "differ_by_source": {k: {"n": int(len(x)), "median_abs_diff_s": round(float(x.abs_diff_s.median()), 1),
                                 "min_s": round(float(x.abs_diff_s.min()), 1), "max_s": round(float(x.abs_diff_s.max()), 1)}
                             for k, x in t[t.verdict == "differ"].groupby("source_a")},
    }
    json.dump(num, open(p, "w"), indent=1)
    print(json.dumps({k: v for k, v in num["geometry"].items() if k != "per_dataset"}, indent=1))
    print(json.dumps({k: v for k, v in num["time"].items()}, indent=1)[:3000])


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("pose", "all"):
        run_pose()
    if what in ("time", "all"):
        run_time()
    if what in ("summary", "all"):
        summary()

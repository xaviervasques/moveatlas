"""Exhaustive unit and amplitude screen of the harmonized records.

Every record of the inertial, force, EEG and EMG families is opened (its
first samples only, see HEAD) and one quantity is measured on the stored
values; each value is compared with a band fixed here, before looking at
the results, from physiology and the canonical unit of the family:

  imu (with gravity)  median |acc| over the first 3,000 valid samples (sample_valid), per present
                      location; pass 0.8-1.25 g. An all-zero trace declared
                      present, and a value near 9.81 (m/s2 left unconverted),
                      are classified separately. Records whose acc_content is
                      linear_no_gravity are measured but not banded.
  force               per-foot 99th percentile of the foot total over the
                      first 20,000 samples, larger foot; pass 200-2,500 N.
  eeg                 1.4826 x MAD per channel after median removal, median
                      over channels, first 60 s; pass 0.5-250 uV.
  emg                 same statistic in the declared unit; pass 1e-4 to 5 mV
                      (0.1 to 5,000 uV); unit unknown is not banded.

Output: results/screen/<family>/<dataset>.csv, resumable (150-s budget per run).
Usage: python screen.py <family> [dataset ...]
"""
import csv, os, sys, time, zipfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c
from moveatlas.datasets.generic import modality_of

BUDGET = float(os.environ.get("BUDGET", "150"))
FIELDS = ["dataset", "container", "record", "subject_ns", "task", "fps", "part",
          "value", "unit", "verdict", "note"]


def robust_amp(x):
    x = x.astype(np.float64)
    if x.ndim == 1:
        x = x[:, None]
    x = x[:, np.isfinite(x).all(axis=0)]
    if x.size == 0:
        return float("nan")
    med = np.median(x, axis=0)
    mad = 1.4826 * np.median(np.abs(x - med), axis=0)
    mad = mad[mad > 0]
    return float(np.median(mad)) if len(mad) else 0.0


def s_imu(zf, pre, m):
    # the first 3,000 VALID samples of each location (sample_valid marks
    # dropouts, stored as zeros; reading raw heads counted a dropout at the
    # start of a recording as an all-zero trace, 2026-09-17)
    svn = c.member(pre, m, "sample_valid")
    sv = c.load_small(zf, svn).astype(bool) if svn else None
    rows = 3000
    if sv is not None and sv.ndim == 2 and not sv.all():
        cum = np.cumsum(sv, axis=0)
        ends = [int(np.searchsorted(cum[:, li], 3000)) + 1 for li in range(sv.shape[1])]
        rows = min(sv.shape[0], max(ends))
    sig, _ = c.npy_head(zf, c.member(pre, m, "signal"), rows)
    cmn = c.member(pre, m, "channel_mask")
    cm = c.load_small(zf, cmn).astype(bool) if cmn else np.ones(sig.shape[1:], bool)
    lidn = c.member(pre, m, "location_ids")
    lid = c.load_small(zf, lidn) if lidn else np.arange(sig.shape[1])
    content = m.get("acc_content") or "with_gravity"
    out = []
    for li in range(sig.shape[1]):
        if not cm[li, :3].all():
            continue
        a = sig[:, li, :3].astype(np.float64)
        ok = np.isfinite(a).all(axis=1)
        if sv is not None and sv.ndim == 2:
            ok &= sv[:len(a), li]
        a = a[ok][:3000]
        if len(a) == 0:
            verdict = "no_valid_samples" if sv is not None else "no_finite"
            out.append(("loc%d" % lid[li], float("nan"), "g", verdict, content)); continue
        v = float(np.median(np.linalg.norm(a, axis=1)))
        if content != "with_gravity":
            verdict = "not_banded"
        elif np.abs(a).max() == 0:
            verdict = "zero_trace"
        elif 0.8 <= v <= 1.25:
            verdict = "pass"
        elif 8.8 <= v <= 10.8:
            verdict = "ms2_suspected"
        else:
            verdict = "out_of_band"
        out.append(("loc%d" % lid[li], v, "g", verdict, content))
    return out


def s_force(zf, pre, m):
    f, _ = c.npy_head(zf, c.member(pre, m, "force"), 20000)
    smn = c.member(pre, m, "sensor_mask")
    sm = c.load_small(zf, smn).astype(bool) if smn else np.ones(f.shape[1:], bool)
    peaks = []
    for foot in range(f.shape[1]):
        if sm[foot, -1]:
            tot = f[:, foot, -1]
        elif sm[foot, :-1].any():
            tot = np.nansum(f[:, foot, :-1][:, sm[foot, :-1]], axis=1)
        else:
            continue
        tot = tot[np.isfinite(tot)]
        if len(tot):
            peaks.append(float(np.percentile(tot, 99)))
    if not peaks:
        return [("feet", float("nan"), "N", "no_signal", "")]
    v = max(peaks)
    unit = str(m.get("unit") or "N")
    verdict = "pass" if 200 <= v <= 2500 else "out_of_band"
    if unit != "N":
        verdict = "not_banded"
    return [("feet", v, unit, verdict, "feet=%d" % len(peaks))]


def s_eeg(zf, pre, m):
    fps = float(m.get("fps") or 256)
    x, _ = c.npy_head(zf, c.member(pre, m, "signal") or pre + "signal.npy", fps * 60)
    v = robust_amp(x)
    unit = str(m.get("unit"))
    verdict = "pass" if (unit == "uV" and 0.5 <= v <= 250) else ("not_banded" if unit != "uV" else "out_of_band")
    return [("channels", v, unit, verdict, "n_channels=%d" % (x.shape[1] if x.ndim == 2 else 1))]


def s_emg(zf, pre, m):
    fps = float(m.get("fps") or 1000)
    x, _ = c.npy_head(zf, c.member(pre, m, "signal") or pre + "signal.npy", fps * 60)
    v = robust_amp(x)
    unit = str(m.get("unit"))
    band = {"mV": (1e-4, 5.0), "uV": (0.1, 5000.0)}.get(unit)
    verdict = "not_banded" if band is None else ("pass" if band[0] <= v <= band[1] else "out_of_band")
    note = "kind=%s" % m.get("signal_kind")
    if m.get("notes") and "FLAG" in str(m.get("notes")).upper():
        note += "; record_flag"
    return [("channels", v, unit, verdict, note)]


def s_pose(zf, pre, m):
    """Thigh/torso length ratio: median over frames whose six joints are all
    valid of mean(hip-knee) / pelvis-neck. Banded 0.5-1.2 for 3D metric
    records only (a 2D projection shortens segments by viewpoint)."""
    xy, _ = c.npy_head(zf, c.member(pre, m, "coords"), 20000)
    jmn = c.member(pre, m, "joint_mask")
    jm = c.load_small(zf, jmn).astype(bool) if jmn else np.ones(15, bool)
    need = [0, 1, 9, 10, 11, 12]
    dim = int(m.get("dim") or (xy.shape[2] if xy.ndim == 3 else 0))
    if xy.ndim != 3 or xy.shape[1] < 15 or not jm[need].all():
        return [("joints", float("nan"), "ratio", "joints_absent", "dim=%d" % dim)]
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
        return [("joints", float("nan"), "ratio", "no_valid_frames", "dim=%d" % dim)]
    torso = np.linalg.norm(p[:, 1] - p[:, 0], axis=1)
    thigh = 0.5 * (np.linalg.norm(p[:, 11] - p[:, 9], axis=1) + np.linalg.norm(p[:, 12] - p[:, 10], axis=1))
    ok = torso > 1e-9
    if ok.sum() < 3:
        return [("joints", float("nan"), "ratio", "degenerate_torso", "dim=%d" % dim)]
    v = float(np.median(thigh[ok] / torso[ok]))
    verdict = ("pass" if 0.5 <= v <= 1.2 else "out_of_band") if dim == 3 else "not_banded"
    return [("joints", v, "ratio", verdict, "dim=%d" % dim)]


SCREEN = {"imu": s_imu, "force": s_force, "eeg": s_eeg, "emg": s_emg, "pose": s_pose}


def main():
    import pandas as pd
    fam = sys.argv[1]
    only = set(sys.argv[2:])
    dem = pd.read_csv(c.up("demographics_public.csv"))
    reg = c.registry().set_index("id")
    # v5: only records whose subject is in the family manifest are screened (13 cmu_mocap containers that repeat an
    # earlier subject folder byte for byte left the manifest at MoveAtlas cb597c3 but stay on disk, gitignored)
    in_manifest = set(pd.read_csv(c.rp(c.MANIFESTS[fam]), usecols=["subject_ns"], low_memory=False).subject_ns)
    t0 = time.time()
    for ds in dem.dataset_id:
        if only and ds not in only:
            continue
        fams = str(dem.set_index("dataset_id").loc[ds, "canonical_families"]).split("|")
        if fam not in fams:
            continue
        dest = c.out("screen", fam, ds + ".csv")
        marker = dest + ".complete"
        if os.path.exists(marker):
            continue
        done = set()
        if os.path.exists(dest):
            with open(dest) as f:
                done = {(r["container"], r["record"]) for r in csv.DictReader(f)}
        new = not os.path.exists(dest)
        finished = True
        with open(dest, "a", newline="") as fo:
            w = csv.writer(fo)
            if new:
                w.writerow(FIELDS)
            for cpath, hint in c.containers(reg.loc[ds, "path"]):
                rel = os.path.relpath(cpath, c.REPO)
                if hint not in (fam, None):
                    continue
                try:
                    metas = c.record_metas(cpath)
                except Exception as e:
                    w.writerow([ds, rel, "", "", "", "", "", "", "", "unreadable", repr(e)[:80]]); continue
                zf = None
                for pre, m in metas:
                    if modality_of(m, hint) != fam:
                        continue
                    if m.get("subject_ns") not in in_manifest:
                        continue
                    rec = pre.strip("/")
                    if (rel, rec) in done:
                        continue
                    if time.time() - t0 > BUDGET:
                        finished = False; break
                    if zf is None:
                        zf = zipfile.ZipFile(cpath)
                    try:
                        res = SCREEN[fam](zf, pre, m)
                    except Exception as e:
                        res = [("", float("nan"), "", "error", repr(e)[:80])]
                    for part, v, unit, verdict, note in res:
                        w.writerow([ds, rel, rec, m.get("subject_ns"), m.get("task"), m.get("fps"),
                                    part, v, unit, verdict, note])
                if zf is not None:
                    zf.close()
                if not finished:
                    break
        if finished:
            open(marker, "w").write("ok\n")
            print(ds, "complete", "%.0fs" % (time.time() - t0), flush=True)
        else:
            print("budget reached at", ds); return
    print("family %s done" % fam)


if __name__ == "__main__":
    main()

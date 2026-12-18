"""Example windows of one served record per canonical family (Figure 2).

Each example is taken from a dataset served by a published record, so a
reader can reload the same record with moveatlas.dataset(id).get_data().
Selection rules are deterministic and stated per family below; the output
is results/examples.npz plus results/examples.json (provenance of every window)."""
import io, json, os, sys, zipfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c

R = c.rp
ex, prov = {}, {}


def arr(zf, pre, m, key, rows=None):
    a, _ = c.npy_head(zf, c.member(pre, m, key), rows)
    return np.array(a)


# pose: stroke_gait_vancriekinge (served), the longest record of the first
# participant of the stroke group; whole record (one gait trial).
cp = R("datasets/pose/stroke_gait_vancriekinge/processed/canonical.npz")
with zipfile.ZipFile(cp) as zf:
    metas = c.record_metas(cp)
    first = next(m["subject_ns"] for p, m in metas if m.get("group") != "able_bodied")
    pre, m = max(((p, mm) for p, mm in metas if mm["subject_ns"] == first), key=lambda t: int(t[1]["n_frames"]))
    coords = arr(zf, pre, m, "coords")
    vm = arr(zf, pre, m, "valid_mask")
ex["pose_coords"], ex["pose_valid"] = coords, vm
prov["pose"] = dict(dataset="stroke_gait_vancriekinge", container=os.path.relpath(cp, c.REPO),
                    record=pre.strip("/"), subject_ns=m["subject_ns"], take=m.get("take"),
                    group=m.get("group"), fps=float(m["fps"]), frames=int(len(coords)), dim=m.get("dim"))

# imu: daphnet, the first record containing a freeze annotation (label 2);
# 40 s window starting 20 s before the first freeze onset.
cp = R("datasets/imu/daphnet/processed/canonical_imu.npz")
with zipfile.ZipFile(cp) as zf:
    for pre, m in c.record_metas(cp):
        lab = arr(zf, pre, m, "label")
        if (lab == 2).any():
            break
    fps = float(m["fps"]); on = int(np.argmax(lab == 2))
    a0, a1 = max(on - int(20 * fps), 0), on + int(20 * fps)
    sig = arr(zf, pre, m, "signal")[a0:a1]
    loc = np.load(io.BytesIO(zf.read(c.member(pre, m, "location_ids"))))
ex["imu_signal"], ex["imu_label"], ex["imu_locations"] = sig[:, :, :3], lab[a0:a1], loc
prov["imu"] = dict(dataset="daphnet", container=os.path.relpath(cp, c.REPO), record=pre.strip("/"),
                   subject_ns=m["subject_ns"], task=m.get("task"), fps=fps, start_sample=a0,
                   samples=int(len(sig)), locations_index=[int(x) for x in loc],
                   location_vocabulary=["head", "trunk", "lower_back", "wrist_L", "wrist_R", "thigh_L", "thigh_R",
                                        "shank_L", "shank_R", "ankle_L", "ankle_R", "foot_L", "foot_R", "pocket"])

# force: physionet_gaitpdb, the first patient record (GaPt*); 12 s from second 20.
cp = R("datasets/imu/physionet_gaitpdb/processed/canonical_force.npz")
with zipfile.ZipFile(cp) as zf:
    for pre, m in c.record_metas(cp):
        if "Pt" in m["subject_ns"]:
            break
    fps = float(m["fps"]); f = arr(zf, pre, m, "force")[int(20 * fps):int(32 * fps)]
ex["force"] = f
prov["force"] = dict(dataset="physionet_gaitpdb", container=os.path.relpath(cp, c.REPO), record=pre.strip("/"),
                     subject_ns=m["subject_ns"], task=m.get("task"), fps=fps, start_s=20, seconds=12)

# emg: gait120, first level-walking record of the first subject; 4 s from the start.
import glob
fs = sorted(glob.glob(R("datasets/emg/gait120/processed/canonical_emg/*level_walking*.npz")))
cp = fs[0]
with zipfile.ZipFile(cp) as zf:
    pre, m = c.record_metas(cp)[0]
    fps = float(m["fps"]); x = arr(zf, pre, m, "signal", int(4 * fps))
ch = m["channels"]
if isinstance(ch, str):
    import ast; ch = ast.literal_eval(ch)
ex["emg"] = x
prov["emg"] = dict(dataset="gait120", container=os.path.relpath(cp, c.REPO), subject_ns=m["subject_ns"],
                   task=m.get("task"), fps=fps, unit=m.get("unit"), seconds=4,
                   channels=["%s %s" % (d.get("muscle"), d.get("side")) for d in ch])

# eeg: pd_rest_eeg_ds004584, first record; 6 s starting at second 30; all channels kept.
fs = sorted(glob.glob(R("datasets/eeg/pd_rest_eeg_ds004584/processed/canonical_eeg/*.npz")))
cp = fs[0]
with zipfile.ZipFile(cp) as zf:
    pre, m = c.record_metas(cp)[0]
    fps = float(m["fps"]); x = arr(zf, pre, {"signal": {"$npy": "signal"}}, "signal", int(36 * fps))[int(30 * fps):]
ch = m["channels"]
if isinstance(ch, str):
    import ast; ch = ast.literal_eval(ch)
ex["eeg"] = x
prov["eeg"] = dict(dataset="pd_rest_eeg_ds004584", container=os.path.relpath(cp, c.REPO), subject_ns=m["subject_ns"],
                   task=m.get("task"), fps=fps, unit=m.get("unit"), start_s=30, seconds=6,
                   channels=["%s-%s" % (d.get("site"), d.get("ref")) for d in ch])

# silhouette: cody_3 external cohorts, the longest record; 10 s from second 10.
cp = R("datasets/pose/cody_3/processed/canonical_silhouette.npz")
with zipfile.ZipFile(cp) as zf:
    metas = c.record_metas(cp)
    pre, m = max(metas, key=lambda t: int(t[1].get("n_frames") or 0))
    fps = float(m["fps"]); a0, a1 = int(10 * fps), int(20 * fps)
    ex["sil_contour"] = arr(zf, pre, m, "contour", a1)[a0:]
    ex["sil_scalars"] = arr(zf, pre, m, "scalars", a1)[a0:]
    ex["sil_detect"] = arr(zf, pre, m, "detect_mask", a1)[a0:]
prov["silhouette"] = dict(dataset="cody_3", container=os.path.relpath(cp, c.REPO), record=pre.strip("/"),
                          subject_ns=m["subject_ns"], fps=fps, start_s=10, seconds=10,
                          scalar_channels=["area", "perimeter", "solidity", "extent", "aspect_ratio",
                                           "orientation_deg", "major_axis", "minor_axis"])

np.savez_compressed(c.out("examples.npz"), **ex)
json.dump(prov, open(c.out("examples.json"), "w"), indent=1)
print(json.dumps(prov, indent=1)[:3000])

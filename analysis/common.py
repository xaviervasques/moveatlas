"""Shared helpers of the descriptor analyses (analysis/).

Every number and figure of the descriptor is computed by a script in this
directory from the registry, the canonical manifests and the record
containers; nothing is typed by hand. Paths resolve from this file's
location, so the scripts run from any working directory."""
import io
import json
import os
import sys
import zipfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, ".."))
# the record containers: datasets/<family>/<id>/processed/ under CORPUS, the root of a local store laid out
# as the code repository (the store the package fills, $MOVEATLAS_STORE or ~/.moveatlas/store, or a checkout)
CORPUS = os.path.abspath(os.environ.get("MOVEATLAS_CORPUS", REPO))
OUT = os.path.abspath(os.environ.get("MOVEATLAS_ANALYSIS_OUT", os.path.join(HERE, "results")))
UP = os.path.join(HERE, "inputs")  # tables of the freeze that the analyses read
sys.path.insert(0, REPO)

FAMILIES = ("pose", "imu", "force", "emg", "eeg", "silhouette")
MANIFESTS = {  # the family manifests of the freeze (analysis/inputs/manifests)
    "pose": "analysis/inputs/manifests/_canonical_manifest.csv.gz",
    "imu": "analysis/inputs/manifests/_canonical_imu_manifest.csv.gz",
    "force": "analysis/inputs/manifests/_canonical_force_manifest.csv.gz",
    "emg": "analysis/inputs/manifests/_canonical_emg_manifest.csv.gz",
    "eeg": "analysis/inputs/manifests/_canonical_eeg_manifest.csv.gz",
    "silhouette": "analysis/inputs/manifests/_canonical_silhouette_manifest.csv.gz",
}
# manifest source token -> registry dataset id, where the two differ
SOURCE_TO_ID = {
    "cody": "cody_1", "cody_external": "cody_3", "modys": "modys_video",
    "ntu": "ntu_rgbd", "cap_sleep_chin": "cap_sleep",
    "cervical_motion": "cervical_motion_multiplanar",
    "seizeit2_emg": "seizeit2", "semg_walking": "physionet_semg_walking",
}
NAMED = {"canonical.npz": "pose", "canonical_imu.npz": "imu",
         "canonical_force.npz": "force", "canonical_silhouette.npz": "silhouette"}
DIRS = {"canonical_eeg": "eeg", "canonical_emg": "emg", "canonical": None}


def rp(*parts):
    return os.path.join(REPO, *parts)


def up(*parts):
    return os.path.join(UP, *parts)


def out(*parts):
    p = os.path.join(OUT, *parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def registry():
    import pandas as pd
    return pd.read_csv(rp("docs", "datasets_index.csv"))


def containers(dataset_path):
    """(path, hint) of the record containers under <path>/processed,
    following moveatlas/datasets/generic.py discover()."""
    base = os.path.join(CORPUS, dataset_path, "processed")
    found = []
    if not os.path.isdir(base):
        return found
    for fname, hint in NAMED.items():
        f = os.path.join(base, fname)
        if os.path.isfile(f):
            found.append((f, hint))
    for dname, hint in DIRS.items():
        d = os.path.join(base, dname)
        if os.path.isdir(d):
            for f in sorted(os.listdir(d)):
                if f.endswith(".npz") and not f.startswith("._"):
                    found.append((os.path.join(d, f), hint))
    return found


def header(zf):
    return json.loads(zf.read("meta.json").decode("utf-8"))


def record_metas(path):
    """[(prefix, meta)] for every record in a container; prefix is the
    member prefix ('' for kind record, 'r000012/' for kind list)."""
    with zipfile.ZipFile(path) as zf:
        h = header(zf)
    if h.get("kind") == "record":
        return [("", h.get("meta", {}))]
    return [("r%06d/" % i, m) for i, m in enumerate(h.get("records", []))]


def npy_head(zf, member, max_rows=None):
    """Read an .npy member of a zip, only its first max_rows along axis 0
    (C order, which np.lib.format writes by default). Returns (array, shape)."""
    with zf.open(member) as f:
        version = np.lib.format.read_magic(f)
        if version == (1, 0):
            shape, fortran, dtype = np.lib.format.read_array_header_1_0(f)
        else:
            shape, fortran, dtype = np.lib.format.read_array_header_2_0(f)
        if dtype.hasobject or fortran:
            raise ValueError("unsupported array layout")
        if not shape:
            return np.frombuffer(f.read(dtype.itemsize), dtype).reshape(()), ()
        n = shape[0] if max_rows is None else min(shape[0], int(max_rows))
        per = int(np.prod(shape[1:])) if len(shape) > 1 else 1
        buf = f.read(n * per * dtype.itemsize)
        return np.frombuffer(buf, dtype).reshape((n,) + tuple(shape[1:])), tuple(shape)


def member(prefix, meta, key):
    v = meta.get(key)
    if isinstance(v, dict) and "$npy" in v:
        return prefix + v["$npy"] + ".npy"
    return None


def load_small(zf, name):
    return np.load(io.BytesIO(zf.read(name)), allow_pickle=False)


def spread(n_total, k):
    """k indices spread evenly over range(n_total), deterministic."""
    if n_total <= k:
        return list(range(n_total))
    return sorted(set(int(round(x)) for x in np.linspace(0, n_total - 1, k)))

"""Amplitude of the two datasets flagged for scale (Harmonization, last paragraph).

For every record of pd_walking_eeg_ds007526 (EEG, declared uV) and of the EMG of
stroke_gait_vancriekinge (declared mV), the 99th percentile of the absolute stored value
over all channels and samples is computed; the script reports the median and the range over
records. Output: results/scale_flags.json, read by the manuscript builder as the namespace s.
"""
import glob
import json
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.environ.get("MOVEATLAS_CORPUS", os.path.join(HERE, "..")))  # the record containers
SETS = {
    "pd_walking_eeg_ds007526": "datasets/eeg/pd_walking_eeg_ds007526/processed/canonical_eeg/*.npz",
    "stroke_gait_vancriekinge": "datasets/*/stroke_gait_vancriekinge/processed/canonical_emg/*.npz",
}


def p99(path):
    z = np.load(path, allow_pickle=False)
    text = bytes(z["meta.json"]).decode("utf-8") if "meta.json" in z.files else ""
    unit = re.search(r"""['"]unit['"]\s*:\s*['"]([^'"]*)['"]""", text)
    a = z["signal"].astype(np.float64)
    return float(np.nanpercentile(np.abs(a), 99)), unit.group(1) if unit else None


out = {}
for name, pat in SETS.items():
    files = sorted(glob.glob(os.path.join(REPO, pat)))
    vals, units = [], set()
    for f in files:
        v, u = p99(f)
        vals.append(v)
        units.add(str(u))
    vals = np.array(vals)
    out[name] = {"records": int(len(vals)), "units": sorted(units),
                 "p99_median": float(np.median(vals)), "p99_min": float(vals.min()),
                 "p99_max": float(vals.max()),
                 # the median rounded to three significant figures, as the text prints it
                 "p99_median_r3": int(float(f"{np.median(vals):.3g}"))}
    print(name, out[name], file=sys.stderr)
with open(os.path.join(os.environ.get("MOVEATLAS_ANALYSIS_OUT", os.path.join(HERE, "results")), "scale_flags.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump(out, fh, indent=1)

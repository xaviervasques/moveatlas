# -*- coding: utf-8 -*-
"""
Walking cadence in four groups
==============================

The same measure on four groups from three datasets and two kinds of signal:
young and older healthy adults (NONAN, acceleration of the lower back),
patients with Parkinson's disease and their controls (gaitpdb, force under
the feet). The end of the page says what such a comparison can and cannot
show.

Download: 490 MB the first time, then read from your computer.
"""
import matplotlib.pyplot as plt
import numpy as np

import moveatlas
from moveatlas.datasets.gaitpdb import cohort_of

N_NONAN = 10


def imu_step_freq(rec):
    sig = rec["signal"][:, 2, 0] - rec["signal"][:, 2, 0].mean()
    spec = np.abs(np.fft.rfft(sig * np.hanning(len(sig))))
    freqs = np.fft.rfftfreq(len(sig), 1 / rec["fps"])
    band = (freqs >= 1.2) & (freqs <= 3.5)
    return freqs[band][np.argmax(spec[band])]


def grf_step_freq(rec):
    """Steps per second from alternating-foot load onsets."""
    both = []
    for foot in (0, 1):
        f = rec["force"][:, foot, 8].astype(float)
        on = (f > 0.05 * np.nanmax(f)).astype(int)
        both.extend(np.where(np.diff(on) == 1)[0] / rec["fps"])
    both = np.sort(both)
    steps = np.diff(both)
    steps = steps[(steps > 0.25) & (steps < 1.5)]
    return 1.0 / np.median(steps) if len(steps) > 10 else np.nan


cohorts = {}
for code, label in (("nonan_gaitprint_young", "healthy young"),
                    ("nonan_gaitprint", "healthy older")):
    ds = moveatlas.dataset(code)
    # one file per subject, named after the subject: files() lists them
    # without downloading anything
    names = [f.rsplit("/", 1)[-1] for f in ds.files() if "/canonical/" in f]
    subs = [f"{code}:{n[:-4]}" for n in names
            if n.endswith(".npz")][:N_NONAN]
    recs, _ = ds.get_data(subjects=subs)
    vals = []
    for s in subs:
        rr = [r for r in recs if r["subject_ns"] == s][:3]
        vals.append(np.mean([imu_step_freq(r) for r in rr]))
    cohorts[label] = np.array(vals)

recs, _ = moveatlas.dataset("physionet_gaitpdb").get_data()
for group, label in (("control", "gaitpdb control"),
                     ("parkinson", "parkinson")):
    per_subj = {}
    for r in recs:
        if cohort_of(r["subject_ns"]) != group:
            continue
        v = grf_step_freq(r)
        if np.isfinite(v):
            per_subj.setdefault(r["subject_ns"], []).append(v)
    cohorts[label] = np.array([np.mean(v) for v in per_subj.values()])

for k, v in cohorts.items():
    print(f"{k:16s} n={len(v):3d}  median {np.median(v):.2f} steps/s")

# %%

fig, ax = plt.subplots(figsize=(7.5, 3.4))
for i, (label, v) in enumerate(cohorts.items()):
    x = np.full(len(v), i) + np.random.default_rng(0).normal(
        0, 0.05, len(v))
    ax.plot(x, v, "o", ms=3.5, alpha=0.5)
    ax.hlines(np.median(v), i - 0.22, i + 0.22, color="black", lw=2)
ax.set_xticks(range(len(cohorts)))
ax.set_xticklabels([f"{k}\n(n={len(v)})" for k, v in cohorts.items()],
                   fontsize=8)
ax.set_ylabel("step frequency (steps/s)")
ax.set_title("Walking cadence across four cohorts (bar = median)",
             loc="left", fontsize=9)
fig.tight_layout()

# %%
# The datasets differ in devices, protocols and instructions, so a
# difference between datasets is not a biological result. Compare groups
# within a dataset (Parkinson against its own controls), and combine several
# datasets by meta-analysis, not by pooling them.

plt.show()

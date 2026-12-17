# -*- coding: utf-8 -*-
"""
All the data on one disease: Parkinson
======================================

This example lists every dataset on Parkinson's disease (code B2 of the
taxonomy) with the way to obtain it, then opens real records of the same
disease from two different modalities.

Download: 2.9 GB the first time, then read from your computer.
"""
import re

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import moveatlas

cat = moveatlas.list_datasets()
b2 = [r for r in cat if "B2" in re.findall(r"[A-E]\d+|M\d+",
                                           r["moveatlas_cells"])]
tour = pd.DataFrame([{ "id": r["id"], "family": r["family"],
                       "access": r["access_case"],
                       "subjects": r["n_subjects"][:12]} for r in b2])
print(f"{len(b2)} Parkinson-cell datasets:")
print(tour.to_string(index=False))

# %%
# The access column says how to obtain each dataset: *hosted* loads in one
# call, *recipe* is rebuilt from its original host, *barrier* needs an
# application or an agreement.

print(tour.access.value_counts().to_dict())

# %%
# First modality, force: vertical ground reaction of a Parkinson patient vs
# a control (PhysioNet gaitpdb; the cohort is encoded in the id by the
# source: Pt = patient, Co = control).

from moveatlas.datasets.gaitpdb import cohort_of

recs, meta = moveatlas.dataset("physionet_gaitpdb").get_data()
pt = next(r for r in recs if cohort_of(r["subject_ns"]) == "parkinson")
co = next(r for r in recs if cohort_of(r["subject_ns"]) == "control")
fig, axes = plt.subplots(2, 1, figsize=(8, 4), sharex=True, sharey=True)
for ax, rec, label in ((axes[0], co, "control"),
                       (axes[1], pt, "parkinson")):
    fs = rec["fps"]
    sl = slice(int(30 * fs), int(45 * fs))
    t = np.arange(rec["force"].shape[0])[sl] / fs
    ax.plot(t, rec["force"][sl, 0, 8], lw=0.8)
    ax.set_ylabel("N")
    ax.set_title(f"{label} ({rec['subject_ns']})", loc="left", fontsize=9)
axes[1].set_xlabel("time (s)")
fig.suptitle("Left-foot vertical GRF, 15 s of walking", fontsize=10)
fig.tight_layout()

# %%
# Second modality, EEG at rest from a Parkinson cohort (OpenNeuro
# ds004584). ``path`` gives the local copy of one file of the dataset.

eeg = moveatlas.dataset("pd_rest_eeg_ds004584")
rec = moveatlas.records.load(eeg.path(
    "pd_rest_eeg_ds004584__pd_rest_eeg_ds004584_sub-040__Rest.npz"))
ax = moveatlas.viz.plot_trace(rec, n_channels=6, t_start=10, t_stop=20)
ax.set_title("Parkinson resting EEG, 6 channels (ds004584, "
             f"{rec['fps']:.0f} Hz)", loc="left", fontsize=9)
plt.tight_layout()

# %%
# The same search works for any sign: tremor is A1, dystonia A4, freezing of
# gait B5, pyramidal syndromes (stroke included) D3. The Taxonomy page lists
# all the codes.

plt.show()

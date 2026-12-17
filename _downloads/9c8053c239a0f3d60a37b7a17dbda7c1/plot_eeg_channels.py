# -*- coding: utf-8 -*-
"""
EEG during movement protocols
=============================

Scalp EEG from a study of walking in Parkinson's disease (OpenNeuro
ds007526). The signal is in microvolts at its original rate of 250 Hz, and
each channel keeps the name given by the source.

Download: 3.9 GB the first time, then read from your computer.
"""

import matplotlib.pyplot as plt
import numpy as np

import moveatlas

# path() gives the local copy of one file of the dataset
ds = moveatlas.dataset("pd_walking_eeg_ds007526")
rec = moveatlas.records.load(ds.path(
    "pd_walking_eeg_ds007526__pd_walking_eeg_ds007526_sub-001__rest.npz"))
print(rec["subject_ns"], rec["task"], rec["signal"].shape,
      rec["fps"], "Hz,", rec["unit"])
print("first channels:", [c["site"] for c in rec["channels"][:8]])

# %%
# A ten-second stack of the first eight channels, mean-centered.

fs = rec["fps"]
sl = slice(int(10 * fs), int(20 * fs))
t = np.arange(rec["signal"].shape[0])[sl] / fs
fig, ax = plt.subplots(figsize=(8, 4))
for k in range(8):
    v = rec["signal"][sl, k] - np.nanmean(rec["signal"][sl, k])
    ax.plot(t, v + k * 120, lw=0.5)
    ax.text(t[0] - 0.3, k * 120, rec["channels"][k]["site"], fontsize=7,
            ha="right", va="center")
ax.set_yticks([])
ax.set_xlabel("time (s)")
ax.set_title("8 of 60 channels at rest (offsets 120 uV)")
fig.tight_layout()
plt.show()

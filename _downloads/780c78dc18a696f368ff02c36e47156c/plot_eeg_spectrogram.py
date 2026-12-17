# -*- coding: utf-8 -*-
"""
Spectrogram of the EEG at rest and during walking
=================================================

One subject of the study of walking in Parkinson's disease (OpenNeuro
ds007526), at rest and walking: the spectrograms of one channel. Walking adds
low-frequency power and broadband artefacts, so EEG recorded during movement
needs its own preprocessing.

Download: 3.9 GB the first time, then read from your computer.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import spectrogram

import moveatlas

ds = moveatlas.dataset("pd_walking_eeg_ds007526")
name = "pd_walking_eeg_ds007526__pd_walking_eeg_ds007526_sub-002__{}.npz"
rest = moveatlas.records.load(ds.path(name.format("rest")))
walk = moveatlas.records.load(ds.path(name.format("walk")))
print("channels:", [c["site"] for c in rest["channels"][:6]], "... fs", rest["fps"])

# %%

CH = 2
fig, axes = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
for ax, rec, label in ((axes[0], rest, "rest"), (axes[1], walk, "walk")):
    sig = np.nan_to_num(rec["signal"][:int(60 * rec["fps"]), CH])
    f, t, S = spectrogram(sig, fs=rec["fps"], nperseg=512, noverlap=384)
    keep = f <= 40
    ax.pcolormesh(t, f[keep], 10 * np.log10(S[keep] + 1e-12),
                  shading="gouraud", cmap="Blues")
    ax.set_title(f"{label} (channel {rec['channels'][CH]['site']})", fontsize=9)
    ax.set_xlabel("time (s)")
axes[0].set_ylabel("frequency (Hz)")
fig.suptitle("60 s spectrograms, same subject, dB scale", fontsize=10)
fig.tight_layout()
plt.show()

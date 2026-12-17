# -*- coding: utf-8 -*-
"""
Force plates and insoles: the gait cycle in newtons
===================================================

Vertical ground-reaction forces from the PhysioNet database on gait in
Parkinson's disease: eight sensors in each insole and the total of each foot,
at 100 Hz. The left and right feet alternate; the irregularity of this rhythm
is one of the oldest quantitative markers of the disease.

Download: 77 MB the first time, then read from your computer.
"""
import matplotlib.pyplot as plt
import numpy as np

import moveatlas

recs, meta = moveatlas.dataset("physionet_gaitpdb").get_data()
print(f"{len(recs)} force records; first subject:",
      recs[0]["subject_ns"], recs[0]["force"].shape)

# %%
# Ten seconds of walking, total force under each foot.

rec = recs[0]
fs = rec["fps"]
sl = slice(int(20 * fs), int(30 * fs))
t = np.arange(rec["force"].shape[0])[sl] / fs
fig, ax = plt.subplots(figsize=(8, 3))
ax.plot(t, rec["force"][sl, 0, 8], lw=1.0, label="left foot")
ax.plot(t, rec["force"][sl, 1, 8], lw=1.0, label="right foot")
ax.set_xlabel("time (s)")
ax.set_ylabel("vertical GRF (N)")
ax.legend(frameon=False)
ax.set_title(f"{rec['subject_ns']} - alternating stance phases")
fig.tight_layout()
plt.show()

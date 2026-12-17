# -*- coding: utf-8 -*-
"""
A clinical scale: botulinum toxin in cervical dystonia
======================================================

Some datasets hold clinical scores rather than signals. ``cdystonia`` is a
randomized trial of botulinum toxin in cervical dystonia: the severity score
TWSTRS over 16 weeks, in three arms. This example needs ``pyreadr``.
"""
import matplotlib.pyplot as plt
import pandas as pd
import pyreadr

import moveatlas

# the extension suggests SPSS, but the file was saved by R: pyreadr reads it
ds = moveatlas.dataset("cdystonia")
df = pyreadr.read_r(ds.path("cdystonia.sav"))["cdystonia"]
df["patient"] = df["site"].astype(str) + ":" + df["id"].astype(str)
print(df.head())
print(f"\n{df['patient'].nunique()} patients across "
      f"{df['site'].nunique()} sites; arms: "
      f"{sorted(df['treat'].unique())}")

# %%
# Each patient (thin lines) and the mean of each arm (thick lines).

fig, ax = plt.subplots(figsize=(7.5, 3.6))
colors = {}
palette = ["#2a78d6", "#eb6834", "#1baf7a"]
for i, (arm, g) in enumerate(df.groupby("treat", observed=True)):
    colors[arm] = palette[i % 3]
    for _, traj in g.groupby("patient"):
        ax.plot(traj["week"], traj["twstrs"], lw=0.4,
                color=colors[arm], alpha=0.25)
    mean = g.groupby("week", observed=True)["twstrs"].mean()
    ax.plot(mean.index, mean.values, lw=2.6, color=colors[arm],
            label=str(arm))
ax.set_xlabel("week")
ax.set_ylabel("TWSTRS severity")
ax.legend(frameon=False, fontsize=8, title="arm")
ax.set_title("Cervical dystonia trial: individual and mean trajectories",
             loc="left", fontsize=9)
fig.tight_layout()

# %%
# Summaries by arm, from the same table:

print(df.groupby(["treat", "week"], observed=True)["twstrs"]
      .mean().unstack().round(1))
plt.show()

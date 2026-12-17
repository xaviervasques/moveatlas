# -*- coding: utf-8 -*-
"""
Every record as a pandas table
==============================

`moveatlas.to_frame(record)` turns any record into a pandas DataFrame with
named columns, indexed by time. Missing values are NaN, never zero. The
usual pandas functions then apply: `.head()`, `.describe()`, resampling,
rolling statistics, joins.

Download: 1.9 GB the first time, then read from your computer.
"""
import matplotlib.pyplot as plt

import moveatlas

# %%
# EMG: columns are muscles (name_side), index is seconds at 2000 Hz.

recs, _ = moveatlas.dataset("gait120").get_data(subjects=["gait120:S001"])
df = moveatlas.to_frame(recs[0])
print(df.head())

# %%
# `.describe()` summarizes the amplitude of each muscle (mV):

print(df.describe().T[["mean", "std", "min", "max"]].round(4).head(6))

# %%
# Force: a two-level column index (foot, sensor).

recs, _ = moveatlas.dataset("physionet_gaitpdb").get_data(
    subjects=["gaitpdb:GaCo01"])
fdf = moveatlas.to_frame(recs[0])
print(fdf[[("left", "total"), ("right", "total")]].head())

# %%
# A one-second rolling mean of the total load, plotted from the table.

ax = (fdf[("left", "total")].rolling(100, center=True).mean()
      .loc[20:40].plot(figsize=(7, 2.6), lw=1))
ax.set_ylabel("left-foot load (N), 1 s rolling mean")
plt.tight_layout()

# %%
# Pose: (joint, axis) columns. This stroke subject has no head marker: the
# column holds NaN, which pandas statistics ignore.

recs, _ = moveatlas.dataset("stroke_gait_vancriekinge").get_data()
rec = next(r for r in recs if not r["valid_mask"].all())
pdf = moveatlas.to_frame(rec)
print(pdf.isna().mean().groupby("joint").mean().sort_values(
    ascending=False).head(4).rename("fraction NaN"))

# %%
# IMU: (location, channel) columns for instrumented slots only.

recs, _ = moveatlas.dataset("nonan_gaitprint").get_data(
    subjects=["nonan_gaitprint:S102"])
idf = moveatlas.to_frame(recs[0])
print(idf.head(3))
plt.show()

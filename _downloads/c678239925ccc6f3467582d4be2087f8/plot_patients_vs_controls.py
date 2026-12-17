# -*- coding: utf-8 -*-
"""
Patients and controls: cohorts, balance, and descriptive statistics
===================================================================

The stroke-gait dataset of Van Criekinge labels every record (1 = stroke,
0 = able-bodied). This example builds the table of the two groups, as in the
first table of an article, and two descriptive figures.

Download: 234 MB the first time, then read from your computer.
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import moveatlas

ds = moveatlas.dataset("stroke_gait_vancriekinge")
records, meta = ds.get_data()
groups = pd.Series([r["group"] for r in records], name="group")
meta = meta.join(groups)
print(meta.head())

# %%
# The cohort table: subjects, records, and recording time per group.

tab = (meta.assign(minutes=meta.n_frames / meta.fps / 60)
       .groupby("group")
       .agg(subjects=("subject_ns", "nunique"),
            records=("subject_ns", "size"),
            minutes=("minutes", "sum")).round(1))
print(tab)

# %%
# Records per subject: stroke subjects were recorded in fewer, longer
# walks; the distribution shows this difference of protocol.

per_subj = meta.groupby(["group", "subject_ns"]).size()
fig, ax = plt.subplots(figsize=(7, 3))
for i, g in enumerate(["able_bodied", "stroke"]):
    v = per_subj[g].to_numpy()
    x = np.random.default_rng(0).normal(i, 0.06, len(v))
    ax.plot(x, v, "o", ms=4, alpha=0.5)
    ax.hlines(np.median(v), i - 0.2, i + 0.2, color="black", lw=2)
ax.set_xticks([0, 1])
ax.set_xticklabels(["able-bodied", "stroke"])
ax.set_ylabel("records per subject")
ax.set_title("Per-subject record counts (bar = median)")
fig.tight_layout()

# %%
# Trial durations per group.

dur = meta.assign(seconds=meta.n_frames / meta.fps)
fig, ax = plt.subplots(figsize=(7, 3))
data = [dur[dur.group == g].seconds for g in ["able_bodied", "stroke"]]
ax.boxplot(data, tick_labels=["able-bodied", "stroke"], widths=0.4)
ax.set_ylabel("trial duration (s)")
ax.set_title("Walking-trial durations per cohort")
fig.tight_layout()

# %%
# Class balance matters for every evaluation that follows: 138 vs 50
# subjects is why MoveAtlas scores with balanced accuracy by default.

print(f"class balance (subjects): "
      f"{meta.groupby('group')['subject_ns'].nunique().to_dict()}")
plt.show()

# -*- coding: utf-8 -*-
"""
A complete study: windows, models, scores, statistics
=====================================================

One dataset from beginning to end: cut the records into windows of fixed
duration, train and test models with splits by subject, look at the score of
each fold, and compare two models with a statistical test.

Download: 234 MB the first time, then read from your computer.
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import wilcoxon

import moveatlas
from moveatlas.evaluations import CrossPatientEvaluation
from moveatlas.paradigms import FixedIntervalWindows
from moveatlas.pipelines import baseline_pipelines

ds = moveatlas.dataset("stroke_gait_vancriekinge")
paradigm = FixedIntervalWindows(duration_s=2.0, label_from="record")
evaluation = CrossPatientEvaluation(n_splits=5, seed=0)
pipes = baseline_pipelines()

res = evaluation.evaluate(paradigm, ds, pipes)
print(res.head())

# %%
# The output is a tidy DataFrame: one row per (fold, pipeline), with the
# balanced-accuracy score and the fold's subject counts. Summarize it:

summary = (res.groupby("pipeline")["score"]
           .agg(["mean", "std", "count"]).round(3))
print(summary)

# %%
# The score of every fold, not only the mean.

names = list(pipes)
fig, ax = plt.subplots(figsize=(7, 3.2))
for i, name in enumerate(names):
    v = res[res.pipeline == name].score.to_numpy()
    x = np.full(len(v), i) + np.linspace(-0.08, 0.08, len(v))
    ax.plot(x, v, "o", ms=6, alpha=0.7)
    ax.hlines(v.mean(), i - 0.2, i + 0.2, color="black", lw=2)
ax.axhline(0.5, color="gray", lw=0.8, ls="--")
ax.text(2.35, 0.505, "chance", fontsize=7, color="gray")
ax.set_xticks(range(len(names)))
ax.set_xticklabels(names, fontsize=8)
ax.set_ylabel("balanced accuracy")
ax.set_title("Stroke vs able-bodied, CrossPatient (5 folds)")
fig.tight_layout()

# %%
# Compare two pipelines on the same folds, with a paired nonparametric
# test. With only 5 folds the p-value is coarse; a real study would combine
# the evidence of several datasets rather than add folds.

a = res[res.pipeline == "StatFeatures + LDA"].sort_values("fold").score
b = res[res.pipeline == "StatFeatures + LogReg"].sort_values("fold").score
stat, p = wilcoxon(a, b)
print(f"LDA vs LogReg, paired Wilcoxon over folds: p = {p:.3f}")
print(f"per-fold differences: {(b.to_numpy() - a.to_numpy()).round(3)}")

# %%
# No subject appears on both sides of a fold. To check it:

records, meta = ds.get_data()
X, y, groups = paradigm.get_data(records)
from moveatlas.evaluations import cross_patient_folds
for k, (tr, te) in enumerate(cross_patient_folds(meta, n_splits=5)):
    s1 = set(meta.iloc[tr].subject_ns)
    s2 = set(meta.iloc[te].subject_ns)
    assert not s1 & s2
print("all folds verified leak-free")
plt.show()

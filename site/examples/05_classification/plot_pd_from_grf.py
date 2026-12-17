# -*- coding: utf-8 -*-
"""
Parkinson from ground-reaction forces
=====================================

The same method on another disease and another signal: patients with
Parkinson's disease against controls, from the vertical force under the feet
(PhysioNet gaitpdb, 93 patients and 72 controls). With a confusion matrix on
held-out patients and a permutation test.

Download: 77 MB the first time, then read from your computer.
"""
import matplotlib.pyplot as plt
import numpy as np
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.metrics import ConfusionMatrixDisplay, balanced_accuracy_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

import moveatlas
from moveatlas.datasets.gaitpdb import cohort_of
from moveatlas.paradigms import FixedIntervalWindows
from moveatlas.pipelines import StatFeatures

records, meta = moveatlas.dataset("physionet_gaitpdb").get_data()
for r in records:                       # attach the eval-only label
    r["label"] = int(cohort_of(r["subject_ns"]) == "parkinson")
    r["signal"] = r["force"]            # windows read 'signal'
records = [r for r in records
           if cohort_of(r["subject_ns"]) != "unknown"]
print(f"{len(records)} walking records")

# %%
# Windows and groups, then a pipeline with its StandardScaler: the features
# are standardized on the training patients of each fold only.

X, y, groups = FixedIntervalWindows(5.0, label_from="record").get_data(
    records)
print(f"{len(y)} five-second windows; class balance "
      f"{np.bincount(y) / len(y)}")

pipe = Pipeline([("features", StatFeatures()),
                 ("standardize", StandardScaler()),
                 ("clf", LinearDiscriminantAnalysis())])

# %%
# Patient-level 5-fold, collecting held-out predictions.

from moveatlas.evaluations import cross_patient_folds
import pandas as pd

wmeta = pd.DataFrame({"subject_ns": groups})
y_true, y_pred, scores = [], [], []
for tr, te in cross_patient_folds(wmeta, n_splits=5):
    model = pipe.fit([X[i] for i in tr], y[tr])
    p = model.predict([X[i] for i in te])
    scores.append(balanced_accuracy_score(y[te], p))
    y_true.extend(y[te])
    y_pred.extend(p)
print(f"balanced accuracy: {np.mean(scores):.3f} +/- {np.std(scores):.3f}")

# %%
# The confusion matrix over all held-out windows.

fig, ax = plt.subplots(figsize=(4, 3.4))
ConfusionMatrixDisplay.from_predictions(
    y_true, y_pred, display_labels=["control", "parkinson"],
    cmap="Blues", colorbar=False, ax=ax)
ax.set_title("Held-out windows, all folds", fontsize=9)
fig.tight_layout()

# %%
# Is the score better than chance? Shuffle the labels between subjects (not
# between windows, which would leak), train again, and see where the real
# score sits among the shuffled ones.

rng = np.random.default_rng(0)
subjects = np.unique(groups)
null = []
for _ in range(10):                      # small for the docs build
    lab = dict(zip(subjects, rng.permutation(
        [int(cohort_of(s) == "parkinson") for s in subjects])))
    y_perm = np.array([lab[g] for g in groups])
    s = []
    for tr, te in cross_patient_folds(wmeta, n_splits=5):
        m = pipe.fit([X[i] for i in tr], y_perm[tr])
        s.append(balanced_accuracy_score(
            y_perm[te], m.predict([X[i] for i in te])))
    null.append(np.mean(s))
print(f"real {np.mean(scores):.3f} vs permuted "
      f"{np.mean(null):.3f} +/- {np.std(null):.3f} "
      f"(max over {len(null)} permutations: {max(null):.3f})")
plt.show()

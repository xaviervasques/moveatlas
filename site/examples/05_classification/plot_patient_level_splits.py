# -*- coding: utf-8 -*-
"""
Splits by subject
=================

In MoveAtlas a subject never appears on both sides of a split. This example
builds five folds over the ``cody_3`` cohort (hyperkinetic movement
disorders) and checks them.

Download: 39 MB the first time, then read from your computer.
"""
import numpy as np

import moveatlas
from moveatlas.evaluations import cross_patient_folds

records, meta = moveatlas.dataset("cody_3").get_data()
print(f"{len(records)} records, {meta['subject_ns'].nunique()} subjects")

# %%
# Build the folds and check the invariant.

for i, (train, test) in enumerate(cross_patient_folds(meta, n_splits=5)):
    s_train = set(meta.iloc[train]["subject_ns"])
    s_test = set(meta.iloc[test]["subject_ns"])
    assert not (s_train & s_test), "patient leak!"
    print(f"fold {i}: {len(s_train)} train subjects, "
          f"{len(s_test)} test subjects, leak-free")

# %%
# ``CrossPatientEvaluation`` uses these folds.

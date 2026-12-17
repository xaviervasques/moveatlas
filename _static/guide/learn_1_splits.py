import matplotlib.pyplot as plt

import moveatlas
from moveatlas.evaluations import CrossPatientEvaluation
from moveatlas.evaluations import cross_patient_folds
from moveatlas.paradigms import FixedIntervalWindows
from moveatlas.pipelines import baseline_pipelines

ds = moveatlas.dataset("stroke_gait_vancriekinge")
records, meta = ds.get_data()

for k, (train, test) in enumerate(cross_patient_folds(meta, n_splits=5)):
    a = set(meta.iloc[train]["subject_ns"])
    b = set(meta.iloc[test]["subject_ns"])
    print(f"fold {k}: {len(a)} subjects to train, "
          f"{len(b)} to test, {len(a & b)} in both")

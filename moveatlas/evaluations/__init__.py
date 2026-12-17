# -*- coding: utf-8 -*-
"""Evaluation splits, always by subject: a subject never appears on both
sides of a split."""
from moveatlas.evaluations.splits import cross_patient_folds
from moveatlas.evaluations.evaluation import CrossPatientEvaluation

__all__ = ["cross_patient_folds", "CrossPatientEvaluation"]

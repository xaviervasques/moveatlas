# -*- coding: utf-8 -*-
"""Paradigms: what a valid sample is, independently of any dataset
(MOABB's Paradigm layer transposed). First concrete paradigm: FixedIntervalWindows. Clinical-task
paradigms (gait, tremor_rest, tapping...) with is_valid(dataset)
compatibility checks are planned."""
from moveatlas.paradigms.windows import FixedIntervalWindows

__all__ = ["FixedIntervalWindows"]

# -*- coding: utf-8 -*-
"""NONAN GaitPrint adapters: two cohorts, two datasets, one protocol.

Subject IDs collide across the cohorts (S009/S013/S019 exist in both with
different content), which is exactly why they are SEPARATE datasets with
separate namespaces (``nonan_gaitprint:`` vs ``nonan_gaitprint_young:``),
per the 2026-08-28 acquisition decision.

Records: canonical IMU contract (14-location grid), one container per subject
holding that subject's trial records, produced by ingest_nonan.py.
"""
from moveatlas.datasets.base import BaseDataset, load_pickle, shard_paths


class _NonanBase(BaseDataset):
    modalities = ("imu",)
    _reldir = None

    def _load(self, store, subjects, modality):
        # per-subject shards let a subjects filter skip whole files: asking
        # for 3 subjects reads (or downloads) 3 files, not the
        # cohort's ~20 GB
        wanted = None
        if subjects:
            wanted = {s.split(":", 1)[-1] for s in subjects}
        records, rows = [], []
        keep = None if wanted is None else (lambda name: name[:-4] in wanted)
        for p in shard_paths(store, self._reldir, keep):
            recs = load_pickle(p)
            for r in recs:
                if subjects and r["subject_ns"] not in subjects:
                    continue
                records.append(r)
                rows.append([self.code, r["subject_ns"], r["task"], "imu",
                             r["n_frames"], r["fps"]])
        return records, rows


class NonanGaitprint(_NonanBase):
    """Healthy older adults (41 subjects, 16-IMU Noraxon, 200 Hz)."""
    code = "nonan_gaitprint"
    _reldir = "datasets/imu/nonan_gaitprint/processed/canonical"


class NonanGaitprintYoung(_NonanBase):
    """Healthy young adults (35 subjects, same protocol, CC0)."""
    code = "nonan_gaitprint_young"
    _reldir = "datasets/imu/nonan_gaitprint_young/processed/canonical"

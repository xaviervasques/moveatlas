# -*- coding: utf-8 -*-
"""Gait120 adapter: the multimodal pilot (one dataset, several streams).

Two harmonized streams under one identity (one dataset, one card, one DOI):
EMG, 12 named right-leg muscles at 2000 Hz in mV, which get_data() returns
by default, and 3D pose at 100 Hz, which get_data(modality="pose") returns.
"""
from moveatlas.datasets import generic
from moveatlas.datasets.base import BaseDataset, load_pickle, shard_paths


class Gait120(BaseDataset):
    code = "gait120"
    modalities = ("emg", "pose")

    def _load(self, store, subjects, modality):
        if modality == "pose":
            return generic.load(store, self.code, "datasets/emg/gait120",
                                subjects, modality)
        # record ids embed the subject; a subjects filter skips whole files
        wanted = None
        if subjects:
            wanted = {s.split(":", 1)[-1] for s in subjects}
        records, rows = [], []
        keep = None if wanted is None else (
            lambda name: any(f"gait120_{w}__" in name for w in wanted))
        for p in shard_paths(
                store, "datasets/emg/gait120/processed/canonical_emg", keep):
            r = load_pickle(p)
            if subjects and r["subject_ns"] not in subjects:
                continue
            records.append(r)
            rows.append([self.code, r["subject_ns"], r["task"], "emg",
                         r["n_frames"], r["fps"]])
        return records, rows

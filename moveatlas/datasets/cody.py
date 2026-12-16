# -*- coding: utf-8 -*-
"""CODY adapter: the authors' own hyperkinetic cohort (hosted tier).

Raw patient video is not part of MoveAtlas and is never distributed
(docs/PRIVACY_GATE.md); what this adapter reads is the canonical 2D-pose
derivative already ingested from cody_3, the canonical source for the
adult labeled cohort. Labels ride on the records and are EVAL-ONLY
(never used for pretraining).

The publishable derived data is PUBLIC since 2026-09-01: the CODY Zenodo
deposit (concept DOI 10.5281/zenodo.22232609, CC BY 4.0), fetched and
md5-verified by tools/fetch/fetch_cody_zenodo.py. This class stays the local,
full-cohort canonical view; a machine without the local records fetches
the deposit and runs the ingestion recipe.

get_data() returns the pose records; modality="silhouette" returns the
silhouette records.
"""
from moveatlas.datasets import generic
from moveatlas.datasets.base import BaseDataset, load_pickle


class Cody(BaseDataset):
    code = "cody_3"
    modalities = ("pose", "silhouette")

    def _load(self, store, subjects, modality):
        if modality == "silhouette":
            return generic.load(store, self.code, "datasets/pose/cody_3",
                                subjects, modality)
        recs = load_pickle(
            store.path("datasets/pose/cody_3/processed/canonical.pkl"))
        records, rows = [], []
        for r in recs:
            if subjects and r["subject_ns"] not in subjects:
                continue
            records.append(r)
            rows.append([self.code, r["subject_ns"], r["take"], "pose",
                         r["n_frames"], r["fps"]])
        return records, rows

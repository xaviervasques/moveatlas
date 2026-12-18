"""Every number quoted by the v4 manuscript that is not already in
inputs/freeze_numbers.json, with its source. Writes results/numbers_v4.json."""
import json
import os
import re
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

F = json.load(open(c.up("freeze_numbers.json")))
N = {"frozen_numbers": "inputs/freeze_numbers.json", "sources": {}}

S = pd.read_csv(c.out("subjects.csv"))
N["identifiers_total"] = int(S.subject_ns.nunique())
N["identifiers_motion_x_clip_level"] = int(S[S.dataset == "motion_x"].subject_ns.nunique())
N["identifiers_excluding_motion_x"] = int(S[S.dataset != "motion_x"].subject_ns.nunique())
fam = S.groupby("subject_ns").family.nunique()
N["subjects_2plus_families"] = int((fam >= 2).sum()); N["subjects_3plus_families"] = int((fam >= 3).sum())
N["sources"]["identifiers"] = "results/subjects.csv (bundle.py over the six manifests)"

R = pd.read_csv(c.out("records_by_source.csv"))
hours = {}
for f, g in R.groupby("family"):
    g = g.sort_values("hours", ascending=False)
    hours[f] = dict(total=round(float(g.hours.sum()), 1), top=g.dataset.iloc[0], top_hours=round(float(g.hours.iloc[0]), 1),
                    fps_unknown=int(g.fps_unknown.sum()))
N["hours_by_family"] = hours
N["hours_total"] = round(float(R.hours.sum()), 0)

I = pd.read_csv(c.out("phenotype_index.csv"))
N["phenotype_index"] = dict(
    human_indexed=int(I[(~I.animal) & I.cell.notna()].dataset.nunique()),
    animal_or_model=int(I[I.animal].dataset.nunique()),
    human_without_cell=int(I[(~I.animal) & I.cell.isna()].dataset.nunique()),
    corrections=int(len(pd.read_csv(c.out("cell_corrections.csv")))),
)
CS = pd.read_csv(c.out("cell_summary.csv")).set_index("cell")
N["cells"] = CS[["catalogued_primary", "catalogued_cohort", "catalogued_context", "harmonized_primary",
                 "harmonized_programmes", "namespaced_subjects", "largest_programme", "largest_share"]].to_dict("index")
N["cells_no_catalogued_dataset"] = [k for k, v in N["cells"].items() if v["catalogued_primary"] + v["catalogued_cohort"] + v["catalogued_context"] == 0]
N["cells_no_harmonized_dataset"] = [k for k, v in N["cells"].items() if v["harmonized_primary"] == 0]
N["cells_single_programme"] = [k for k, v in N["cells"].items() if v["harmonized_programmes"] == 1]
N["cells_cody_only"] = [k for k, v in N["cells"].items() if v["harmonized_programmes"] == 1 and v["largest_programme"] == "cody"]
hpo = pd.read_csv(c.rp("docs", "hpo_movement_terms.csv"))
links = (hpo["moveatlas_cells"] if "moveatlas_cells" in hpo else hpo["moamb_cells"]).dropna().astype(str).str.split(r"[|;, ]+").explode()
links = links[links.str.match(r"^[A-E][1-8]$")]
N["hpo"] = dict(terms=int(len(hpo)), term_cell_links=int(len(links)), cells_with_terms=int(links.nunique()))

screens = {}
for f in ("imu", "force", "eeg", "emg", "pose"):
    d = pd.read_csv(c.out(f"screen_{f}.csv.gz"), low_memory=False)
    out_mask = d.verdict.isin(["out_of_band", "ms2_suspected", "zero_trace", "no_valid_frames"])
    rec_key = ["dataset", "container", "record"]
    screens[f] = dict(
        rows=int(len(d)), records=int(d.drop_duplicates(rec_key).shape[0]) if f == "imu" else int(len(d)),
        passed=int((d.verdict == "pass").sum()), outside=int(out_mask.sum()), not_banded=int((d.verdict == "not_banded").sum()),
        verdicts={k: int(v) for k, v in d.verdict.value_counts().items()},
        outside_by_dataset={k: int(v) for k, v in d[out_mask].groupby("dataset").size().sort_values(ascending=False).items()},
        rows_by_dataset={k: int(v) for k, v in d.groupby("dataset").size().items()},
        not_banded_by_dataset={k: int(v) for k, v in d[d.verdict == "not_banded"].groupby("dataset").size().items()},
    )
imu = pd.read_csv(c.out("screen_imu.csv.gz"))
screens["imu"]["outside_records"] = int(imu[imu.verdict.isin(["out_of_band", "ms2_suspected", "zero_trace"])].drop_duplicates(["dataset", "container", "record"]).shape[0])
screens["imu"]["ms2_by_dataset"] = {k: int(v) for k, v in imu[imu.verdict == "ms2_suspected"].groupby("dataset").size().items()}
screens["imu"]["ms2_records"] = int(imu[imu.verdict == "ms2_suspected"].drop_duplicates(["dataset", "record"]).shape[0])
banded = imu[imu.verdict != "not_banded"]
screens["imu"]["banded_traces"] = int(len(banded))
N["screens"] = screens
N["sources"]["screens"] = "results/screen_<family>.csv.gz (screen.py, every record)"

DEM = pd.read_csv(c.up("demographics_public.csv"))
rows = []
for _, r in DEM.iterrows():
    m = re.match(r"^\s*~?([\d,]+)\s*$", str(r.n_subjects_registry))
    if m:
        reg = float(m.group(1).replace(",", ""))
        rows.append((r.dataset_id, reg, float(r.n_subjects_canonical)))
B = pd.DataFrame(rows, columns=["ds", "reg", "ns"])
off = B[(B.ns / B.reg > 1.25) | (B.ns / B.reg < 0.8)]
N["registry_vs_namespaced"] = dict(numeric=int(len(B)), differ_25pct=int(len(off)), datasets=sorted(off.ds.tolist()))

INV = pd.read_csv(c.up("table_inventory.csv"))
N["access"] = dict(
    denominator=int(len(INV)),
    by_channel={ch: {k: int(v) for k, v in g.final_outcome.value_counts().items()} for ch, g in INV.groupby("channel_class")},
    by_case={ch: {k: int(v) for k, v in g.final_outcome.value_counts().items()} for ch, g in INV.groupby("access_case")},
    outcome_source={k: int(v) for k, v in INV.outcome_source.value_counts().items()},
)
TR = pd.read_csv(c.up("table_records.csv"))
N["records_licences"] = {k: int(v) for k, v in TR.licence.value_counts().items()}
N["records_other_open"] = sorted(TR[TR.licence == "other-open"].dataset_id.tolist())
json.dump(N, open(c.out("numbers_v4.json"), "w"), indent=1, default=str)
print(json.dumps({k: v for k, v in N.items() if k not in ("cells",)}, indent=1, default=str)[:9000])

"""Main and supplementary tables of the v4 descriptor, from the registry, the
manifests, the screens and the phenotype index. Writes results/tables/*.csv."""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

F = json.load(open(c.up("freeze_numbers.json")))
N = json.load(open(c.out("numbers_v4.json")))
R = pd.read_csv(c.out("records_by_source.csv"))
I = pd.read_csv(c.out("phenotype_index.csv"))
DEM = pd.read_csv(c.up("demographics_public.csv")).set_index("dataset_id")
INV = pd.read_csv(c.up("table_inventory.csv")).set_index("dataset_id")
REG = pd.read_csv(c.rp("docs", "datasets_index.csv")).set_index("id")
TR = pd.read_csv(c.up("table_records.csv")).set_index("dataset_id")
REFS = json.load(open(c.up("refs.json")))
FAML = {"pose": "Pose", "imu": "Inertial", "force": "Force", "emg": "Surface EMG", "eeg": "EEG", "silhouette": "Silhouette"}
os.makedirs(c.out("tables"), exist_ok=True)
import re as _re
WORK = _re.compile(r"DECIDED|SETTLED|RESOLVED|owner|ruling|TBD|UNRESOLVED|verify|re-verify|GO\b|session|handoff|sweep's|JS-only|UNDECIDED|DISCREPANCY|pointer|NOT YET|confirm|INTERNAL|precedent|adjudicat|fetch for|must be read", _re.I)


def clean_note(v):
    if not isinstance(v, str):
        return v
    v = _re.split(r"(?<=[a-z0-9)])\.\s+(?=[A-Z])", v)[0]
    parts = _re.split(r"(?<=[;])\s+|,\s+(?=[A-Z]{3,})", v)
    kept = [p for p in parts if not WORK.search(p)]
    head = _re.split(r"[(;:,]", v)[0].strip()
    out = " ".join(kept).strip() or (head if head and not WORK.search(head) else "see data card")
    out = _re.sub(r"\s*\([^)]*(DECIDED|SETTLED|RESOLVED|UNDECIDED|owner|ruling|verif|20\d\d-\d\d)[^)]*\)", "", out, flags=_re.I)
    return out[:180]


def clean_count(v):
    v = str(v)
    if "unresolved" in v.lower():
        return "not stated"
    return _re.sub(r"\s*\(.*\)", "", v)[:40]

# Table 1
UNIT = {"pose": "normalized: root-centred, divided by pelvis to neck length", "imu": "g, deg s⁻¹, µT",
        "force": "N", "emg": "mV or \u00b5V as documented, else unknown", "eeg": "µV, per-channel site and reference",
        "silhouette": "centred, divided by median major axis"}
ARR = {"pose": "coords (T, 15, 3), depth zero for 2D; joint_mask (15); coord_mask (T, 15); valid_mask (T, 15); scale", "imu": "signal (T, L, 9); location_ids (L); channel_mask (L, 9); acc_content",
       "force": "force (T, 2, 9); sensor_mask (2, 9)", "emg": "signal (T, C); channel table (kind, muscle, side, placement, resolved); unit; signal_kind",
       "eeg": "signal (T, C); channels (site, reference); unit; bad_channels; aux streams", "silhouette": "contour (T, 64, 2); scalars (T, 8); detect_mask (T); scale"}
MASK = {"pose": "joint and per-frame masks", "imu": "channel mask; per-sample validity where provided",
        "force": "sensor mask", "emg": "channel table with identity flag", "eeg": "declared bad channels",
        "silhouette": "per-frame detection mask"}
rows = []
for f in ["pose", "imu", "force", "emg", "eeg", "silhouette"]:
    h = F["harmonization"][f]; hb = N["hours_by_family"][f]
    gg = R[R.family == f].sort_values("hours", ascending=False)
    hb = dict(total=float(gg.hours.sum()), top=gg.dataset.iloc[0], top_hours=float(gg.hours.iloc[0]))
    fps = h["fps"]
    rows.append({"Family": FAML[f], "Datasets": h["datasets"], "Records": f"{h['records']:,}", "Subject identifiers": f"{h['subjects']:,}",
                 "Native rate, Hz (min–max)": f"{round(fps[0], 2):,g}–{fps[2]:,.0f}",
                 "Hours": f"{hb['total']:,.0f}", "Largest contributor to hours": f"{hb['top']} ({hb['top_hours']:,.0f})",
                 "Arrays": ARR[f], "Canonical unit": UNIT[f], "Refused audit rows": h["refused"]})
rows.append({"Family": "All", "Datasets": F["harmonized_datasets"], "Records": f"{F['harmonized_records']:,}",
             "Subject identifiers": f"{F['subjects_distinct']:,}", "Native rate, Hz (min–max)": "",
             "Hours": f"{F['harmonized_hours']:,}", "Largest contributor to hours": "", "Arrays": "", "Canonical unit": "", "Refused audit rows": ""})
pd.DataFrame(rows).to_csv(c.out("tables", "table3_families.csv"), index=False)

# Table 2. The licence column is read from docs/license_matrix.csv (the terms
# as verified at the source), reduced to a short label; for a hosted dataset
# the label must equal the licence of its published record (table_records.csv).
LM = pd.read_csv(c.rp("docs", "license_matrix.csv")).drop_duplicates("id").set_index("id")
LICMAP = {"cc-by-4.0": "CC BY 4.0", "cc0-1.0": "CC0 1.0", "odc-by-1.0": "ODC-By 1.0", "etalab-2.0": "etalab 2.0",
          "mit": "MIT", "cc-by-nc-sa-4.0": "CC BY-NC-SA 4.0"}
_CC = _re.compile(r"\bCC[ -]?BY(?:-(?:NC|SA|ND))*(?:[ -]?\d\.\d)?|\bCC0(?:[ -]?1\.0)?|\bODC-By(?:[ -]?1\.0)?|\betalab[ -]?2\.0|\bMIT\b", _re.I)


def licence_label(ds):
    txt = str(LM.loc[ds, "license"]) if ds in LM.index else ""
    m = _CC.search(txt)
    if m:
        t = m.group(0).replace("-BY", " BY").replace("CC-", "CC ")
        t = _re.sub(r"(?i)^cc0.*", "CC0 1.0", t)
        t = _re.sub(r"(?i)^odc-by.*", "ODC-By 1.0", t)
        t = _re.sub(r"(?i)^etalab.*", "etalab 2.0", t)
        return t if _re.search(r"\d\.\d|MIT", t) else t + " 4.0"
    head = _re.split(r"\s*\(", txt)[0].strip().rstrip(".;:,")
    par = _re.search(r"\((no [^,;)]*)", txt)          # "(no explicit reuse licence shown ...)"
    if par:
        head += ", " + par.group(1).strip()
    words = head.split(" ")
    if words and words[0] == "NO":
        words[0] = words[0].lower()                   # "NO data licence exists" -> "no data licence exists"
    head = " ".join(words)
    return head if head and not WORK.search(head) else "see data card"


fam_of = R.groupby("dataset").family.apply(lambda s: ", ".join(FAML[x] for x in ["pose", "imu", "force", "emg", "eeg", "silhouette"] if x in set(s)))
rec_of = R.groupby("dataset").records.sum()
prim = I[(I.level == "primary") & I.harmonized].groupby("dataset").cell.apply(lambda s: ", ".join(sorted(s)))
ctx = I[(I.level != "primary") & I.harmonized].groupby("dataset").cell.apply(lambda s: ", ".join(sorted(s)))
rows = []
for ds in sorted(DEM.index):
    lic = licence_label(ds)
    if INV.loc[ds, "access_case"] == "hosted":
        rec = LICMAP.get(TR.licence.get(ds), TR.licence.get(ds))
        if rec == "other-open":
            # the record carries the source's own terms (e.g. cmu_mocap):
            # the source label must then be one of no standard licence
            assert lic not in LICMAP.values() and lic != "see data card", (ds, lic, rec)
        else:
            assert lic == rec, (ds, lic, rec)
    cells = prim.get(ds, "")
    if ds in ctx.index:
        cells += f" (context {ctx[ds]})"
    rows.append({"Dataset": ds, "References": "[" + "; ".join(f"@{k}" for k in REFS["dataset_refs"][ds]) + "]",
                 "Families": fam_of.get(ds, ""), "Index cells": cells, "Subject identifiers": f"{int(DEM.loc[ds, 'n_subjects_canonical']):,}",
                 "Records": f"{int(rec_of.get(ds, 0)):,}", "Access case": INV.loc[ds, "access_case"], "Licence": lic})
pd.DataFrame(rows).to_csv(c.out("tables", "table2_sources.csv"), index=False)

# Table 3 screens: every cell from results/numbers_v4.json (screens) and, for
# the direction of an out-of-band value, from the screen rows themselves.
S = N["screens"]
SCR = {f: pd.read_csv(c.out(f"screen_{f}.csv.gz"), low_memory=False) for f in ("imu", "force", "eeg", "emg", "pose")}
BAND = {"imu": (0.8, 1.25), "force": (200, 2500), "eeg": (0.5, 250), "emg": (1e-4, 5), "pose": (0.5, 1.2)}
FLAG = {("eeg", "pd_walking_eeg_ds007526"): "flagged for scale", ("emg", "stroke_gait_vancriekinge"): "flagged for scale"}
def fmt(x): return f"{x:,}"


def largest(f, k=3):
    """The k datasets with most out-of-band rows, with the split above and
    below the band and the record flag where one exists."""
    d = SCR[f]
    d = d[d.verdict == "out_of_band"].copy()
    v = d.value.astype(float)
    if f == "emg":                                   # band in mV; uV rows converted
        v = v.where(d.unit != "uV", v / 1000.0)
    d["side"] = np.where(v < BAND[f][0], "below", "above")
    out = []
    for ds, g in sorted(d.groupby("dataset"), key=lambda t: -len(t[1]))[:k]:
        n_hi, n_lo = int((g.side == "above").sum()), int((g.side == "below").sum())
        split = [x for x in (f"{n_hi:,} above" if n_hi else "", f"{n_lo:,} below" if n_lo else "") if x]
        note = "; ".join(split + ([FLAG[(f, ds)]] if (f, ds) in FLAG else []))
        out.append(f"{ds} {len(g):,} ({note})")
    return ", ".join(out)


def not_banded(f, why):
    nb = S[f]["not_banded_by_dataset"]
    if not nb:
        return "0"
    parts = ", ".join(f"{k} {v:,}" for k, v in sorted(nb.items(), key=lambda t: -t[1]))
    return f"{fmt(S[f]['not_banded'])} ({why}: {parts})"


P = S["pose"]; PV = P["verdicts"]
_ps = pd.read_csv(c.out("screen_pose.csv.gz"), usecols=["subject_ns", "verdict", "note"], low_memory=False)
_md = pd.read_csv(c.rp(c.MANIFESTS["pose"]), usecols=["subject_ns", "dim"], low_memory=False)
_md = _md.groupby("subject_ns").dim.agg(lambda s: int(s.iloc[0]) if s.nunique() == 1 else -1)
_nv = _ps[_ps.verdict == "no_valid_frames"]
_nvdim = _nv.note.astype(str).str.extract(r"dim=(\d+)", expand=False).astype(float).fillna(_nv.subject_ns.map(_md))
assert _nvdim.isin([2, 3]).all()
NV2 = int((_nvdim == 2).sum())  # pose records without valid frames, by dimension
NV3 = int((_nvdim == 3).sum())
t3 = [
    {"Family": "Inertial", "Quantity": "median |acceleration| per location trace, first 3,000 samples", "Band": "0.8\u20131.25 g",
     "Measured": f"{fmt(S['imu']['rows'])} traces from {fmt(S['imu']['records'])} records", "Within band": fmt(S["imu"]["passed"]),
     "Outside band": f"{fmt(S['imu']['outside'])} traces from {fmt(S['imu']['outside_records'])} records",
     "Not banded": not_banded("imu", "gravity removed"), "Largest sources outside band": largest("imu")},
    {"Family": "Force", "Quantity": "larger per-foot 99th percentile of vertical force", "Band": "200\u20132,500 N",
     "Measured": f"{fmt(S['force']['rows'])} records", "Within band": fmt(S["force"]["passed"]), "Outside band": fmt(S["force"]["outside"]),
     "Not banded": not_banded("force", "unit undeclared"), "Largest sources outside band": largest("force")},
    {"Family": "EEG", "Quantity": "robust amplitude (1.4826 \u00d7 MAD), median over channels, first 60 s", "Band": "0.5\u2013250 \u00b5V",
     "Measured": f"{fmt(S['eeg']['rows'])} records", "Within band": fmt(S["eeg"]["passed"]), "Outside band": fmt(S["eeg"]["outside"]),
     "Not banded": not_banded("eeg", "unit undeclared"), "Largest sources outside band": largest("eeg")},
    {"Family": "Surface EMG", "Quantity": "robust amplitude in the declared unit, first 60 s", "Band": "10\u207b\u2074\u20135 mV",
     "Measured": f"{fmt(S['emg']['rows'])} records", "Within band": fmt(S["emg"]["passed"]), "Outside band": fmt(S["emg"]["outside"]),
     "Not banded": not_banded("emg", "unit undeclared or assumed"), "Largest sources outside band": largest("emg")},
    {"Family": "Pose", "Quantity": "thigh to torso length ratio, median over valid frames (3D records)", "Band": "0.5\u20131.2",
     "Measured": f"{fmt(P['rows'])} records, {fmt(P['rows'] - P['not_banded'] - NV2)} in 3D", "Within band": fmt(P["passed"]),
     "Outside band": f"{fmt(PV.get('out_of_band', 0))} (and {fmt(NV3)} without valid frames, "
                     f"{fmt(PV.get('joints_absent', 0))} lacking a joint)",
     "Not banded": f"{fmt(P['not_banded'] + NV2)} (2D)", "Largest sources outside band": largest("pose", 2)},
]
assert P["passed"] + PV.get("out_of_band", 0) + PV.get("no_valid_frames", 0) + PV.get("joints_absent", 0) + P["not_banded"] == P["rows"]
pd.DataFrame(t3).to_csv(c.out("tables", "table4_screens.csv"), index=False)

# Table 4 access
A = N["access"]["by_channel"]
LBL = [("open", "Open download"), ("registration", "Registration"), ("application", "Application or agreement"), ("own_deposit", "Own deposit")]
rows = []
for k, lab in LBL:
    d = A[k]
    rows.append({"Channel": lab, "Datasets": sum(d.values()), "Obtained": d.get("success", 0), "Pending": d.get("pending", 0),
                 "Not attempted (documented barrier)": d.get("barrier", 0),
                 "Not obtained (blocked, refused, withdrawn)": d.get("blocked", 0) + d.get("refused", 0) + d.get("silent", 0),
                 "Not applicable": d.get("not_applicable", 0)})
tot = {k: sum(r[k] for r in rows) for k in rows[0] if k != "Channel"}
rows.append({"Channel": "All", **tot})
pd.DataFrame(rows).to_csv(c.out("tables", "table5_access.csv"), index=False)

# Supplementary tables
S1 = pd.read_csv(c.up("table_records.csv"))
S1 = S1[["dataset_id", "family", "title", "doi", "licence", "n_files", "gigabytes", "content", "source_doi"]]
S1.columns = ["Dataset", "Registry family", "Title", "Record DOI", "Licence", "Files", "Size (GB)", "Content", "Source identifier"]
S1.to_csv(c.out("tables", "S5_records.csv"), index=False)

lv = I[~I.animal & I.cell.notna()]
cells_by = {lvl: lv[lv.level == lvl].groupby("dataset").cell.apply(lambda s: ", ".join(sorted(s))) for lvl in ("primary", "cohort", "context")}
# the citation of every catalogued dataset: the deposit's DOI, else the
# article's (docs/citations.csv, build_citations.py)
CIT = pd.read_csv(c.rp("docs", "citations.csv"))
CIT = pd.concat([CIT, pd.read_csv(c.up("citations_new.csv"))], ignore_index=True)  # v5 and v8: refs_new_v5.py
CIT = CIT[CIT.doi.notna() & CIT.kind.isin(["data", "paper"])]
cite_of = {}
for kind in ("paper", "data"):          # data wins: written last
    for _, x in CIT[CIT.kind == kind].iterrows():
        cite_of[x.dataset] = "doi:" + str(x.doi)
rows = []
for ds, r in REG.iterrows():
    inv = INV.loc[ds] if ds in INV.index else None
    rows.append({"Dataset": ds, "Registry family": r.family, "Title": r.title, "Link": r.link,
                 "Citation": cite_of.get(ds, ""), "Licence (as verified)": r.license,
                 "Redistribution": r.redistribution, "Access case": None if inv is None else inv.access_case,
                 "Acquisition outcome": None if inv is None else inv.final_outcome, "Channel": None if inv is None else inv.channel_class,
                 "Harmonized": ds in DEM.index, "Primary cells": cells_by["primary"].get(ds, ""),
                 "Cohort-level cells": cells_by["cohort"].get(ds, ""), "Context cells": cells_by["context"].get(ds, ""),
                 "Animal or cellular model": bool(I[I.dataset == ds].animal.any())})
cat = pd.DataFrame(rows)
cat = cat[cat.Dataset != "visionmd"]
cat["Licence (as verified)"] = cat["Licence (as verified)"].map(clean_note)
cat["Redistribution"] = cat["Redistribution"].map(lambda v: "yes" if str(v).lower().startswith("yes") else ("no" if str(v).lower().startswith("no") else clean_note(v)))
cat.to_csv(c.out("tables", "S1_catalogue.csv"), index=False)

rows = []
for ds, r in DEM.iterrows():
    rows.append({"Dataset": ds, "Families": fam_of.get(ds, ""), "Subjects stated by the registry": clean_count(r.n_subjects_registry),
                 "Namespaced identifiers": int(r.n_subjects_canonical), "Records": int(rec_of.get(ds, 0)),
                 "Age statement (source)": r.age_statement, "Sex statement (source)": r.sex_statement, "Source of statements": r.demographics_url})
pd.DataFrame(rows).to_csv(c.out("tables", "S2_harmonized.csv"), index=False)

known = []
for f in ("imu", "force", "eeg", "emg", "pose"):
    d = pd.read_csv(c.out(f"screen_{f}.csv.gz"), low_memory=False)
    bad = d[d.verdict.isin(["out_of_band", "ms2_suspected", "zero_trace", "no_valid_frames"])]
    bad.assign(family=f).to_csv(c.out("tables", f"S6_records_{f}.csv"), index=False)
    for (ds, v), g in bad.groupby(["dataset", "verdict"]):
        known.append({"Family": FAML[f], "Dataset": ds, "Verdict": v, "Rows": len(g), "Rows screened": int((d.dataset == ds).sum()),
                      "Median value": round(float(g.value.median()), 4) if g.value.notna().any() else None, "Unit": g.unit.iloc[0]})
pd.DataFrame(known).to_csv(c.out("tables", "S6_known_issues.csv"), index=False)
pd.read_csv(c.out("cell_corrections.csv")).rename(columns={"dataset": "Dataset", "registry_string": "Registry string",
    "index_string": "String used for the index", "reason": "Reason"}).to_csv(c.out("tables", "S4_corrections.csv"), index=False)
cs = pd.read_csv(c.out("cell_summary.csv"))
cs.to_csv(c.out("tables", "S3_cells.csv"), index=False)
print("tables written")

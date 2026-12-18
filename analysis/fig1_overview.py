"""Figure 1: the resource at a glance.

(a) The five stages every catalogued dataset passes, with the counts at the
freeze (inputs/freeze_numbers.json, results/phenotype_index.csv).
(b) What a user receives: the layout of a published record, the anatomy of a
record container and the three calls that resolve the access cases."""
import json
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402
import style as st  # noqa: E402

st.setup()
F = json.load(open(c.up("freeze_numbers.json")))
I = pd.read_csv(c.out("phenotype_index.csv"))
n_indexed = I[(~I.animal) & I.cell.notna()].dataset.nunique()
H = F["harmonization"]
INV = pd.read_csv(c.up("table_inventory.csv"))
N_CAT = len(INV)
CASES = INV.access_case.value_counts().to_dict()
N_ANIMAL = F["registry_animal"]
N_HPO = int(pd.read_csv(c.out("cell_summary.csv")).hpo_anchors.notna().sum())
TRS = pd.read_csv(c.up("table_records.csv"))
N_SOURCE_FORM = int(((TRS.content != "canonical records") & ~TRS.source_doi.astype(str).str.contains("22232609")).sum())
N_SERVED = F["availability"]["served"]["datasets"]

fig = plt.figure(figsize=(st.WIDTH, 104 * st.MM))
ax = fig.add_axes([0, 0.45, 1, 0.55]); ax.set_xlim(0, 180); ax.set_ylim(0, 53); ax.axis("off")
bx = fig.add_axes([0, 0, 1, 0.42]); bx.set_xlim(0, 180); bx.set_ylim(0, 44); bx.axis("off")

W, GAP, Y0, HGT = 31.4, 4.7, 3, 47
xs = [2 + i * (W + GAP) for i in range(5)]
heads = ["Search and catalogue", "Phenotype index", "Licence and access", "Harmonization", "Release"]
for i, (x, hd) in enumerate(zip(xs, heads)):
    ax.add_patch(FancyBboxPatch((x, Y0), W, HGT, boxstyle="round,pad=0,rounding_size=1.6",
                                facecolor="#f7f9fc", edgecolor="#c9d6e6", lw=0.6))
    ax.text(x + 2, Y0 + HGT - 4, f"{i + 1}  {hd}", fontsize=7, fontweight="bold", va="center", color=st.BLUE_DARK)
    if i < 4:
        ax.add_patch(FancyArrowPatch((x + W + 0.6, Y0 + HGT / 2), (x + W + GAP - 0.6, Y0 + HGT / 2),
                                     arrowstyle="-|>", mutation_scale=7, color=st.INK2, lw=0.8))


def body(x, y, lines, size=6):
    for k, (txt, kw) in enumerate(lines):
        ax.text(x + 2, y - k * 4.1, txt, fontsize=kw.get("size", size), va="top",
                color=kw.get("color", st.INK), fontweight=kw.get("weight", "normal"))


top = Y0 + HGT - 8.5
body(xs[0], top, [
    (f"{N_CAT} datasets", {"size": 9, "weight": "bold"}),
    (f"{N_CAT - N_ANIMAL} human, {N_ANIMAL} animal", {}),
    ("repository APIs, review", {"color": st.INK2}),
    ("bibliographies, citation", {"color": st.INK2}),
    ("chasing; dated campaigns", {"color": st.INK2}),
    ("every row a data card and", {"color": st.INK2}),
    ("a registry entry", {"color": st.INK2}),
])
body(xs[1], top, [
    ("30 cells", {"size": 9, "weight": "bold"}),
    ("hyperkinetic A1-A8", {}), ("hypokinetic B1-B5", {}), ("normal C1-C3", {}),
    ("comorbidity D1-D7, E1-E7", {}),
    (f"{n_indexed} human datasets indexed", {"color": st.INK2}),
    (f"{N_HPO} cells with HPO anchors", {"color": st.INK2}), ("primary, cohort or context", {"color": st.INK2}),
])
body(xs[2], top, [("3 access cases", {"size": 9, "weight": "bold"})])
cases = [("hosted", CASES["hosted"]), ("recipe", CASES["recipe"]), ("barrier", CASES["barrier"])]
tot = sum(v for _, v in cases)
yb = top - 7.2
for k, (nm, v) in enumerate(cases):
    ax.add_patch(plt.Rectangle((xs[2] + 2, yb - k * 4.4 - 2.4), (W - 14) * v / 82, 2.6, color=st.ACCESS[nm], lw=0))
    ax.text(xs[2] + 3 + (W - 14) * v / 82, yb - k * 4.4 - 1.1, f"{nm} {v}", fontsize=6, va="center")
body(xs[2], yb - 12.5, [("licence read at the source", {"color": st.INK2}), ("at fetch time, dated; every", {"color": st.INK2}),
                       ("file sha256-journaled", {"color": st.INK2})])
body(xs[3], top, [(f"{F['harmonized_datasets']} datasets, 6 families", {"size": 7.5, "weight": "bold"})])
fam = [("pose", "pose"), ("imu", "inertial"), ("force", "force"), ("emg", "EMG"), ("eeg", "EEG"), ("silhouette", "silhouette")]
for k, (f, lab) in enumerate(fam):
    col, row = k % 2, k // 2
    ax.text(xs[3] + 2 + col * 15.5, top - 5.2 - row * 3.9, f"{lab} {H[f]['datasets']}", fontsize=6, va="top")
body(xs[3], top - 17.5, [
    (f"{F['harmonized_records']:,} records", {"size": 7, "weight": "bold"}),
    (f"{F['harmonized_hours']:,} hours", {}),
    ("native rates and units,", {"color": st.INK2}), ("validity masks, refusals", {"color": st.INK2}),
    ("logged, never interpolated", {"color": st.INK2}),
])
body(xs[4], top, [
    (f"{F['published_records']} records", {"size": 9, "weight": "bold"}),
    (f"on Zenodo, {F['records_total_gb']} GB,", {}), ("one DOI per dataset", {}),
    (f"{N_SERVED} harmonized, {N_SOURCE_FORM} in source", {"color": st.INK2}), ("form; Python package with", {"color": st.INK2}),
    ("access enforcement, loaders,", {"color": st.INK2}), ("subject-level splits", {"color": st.INK2}),
])
ax.text(0.8, 52.5, "a", fontsize=8, fontweight="bold", va="top")

# b
bx.text(0.8, 43, "b", fontsize=8, fontweight="bold", va="top")
mono = dict(family="monospace", fontsize=5.6, va="top", color=st.INK)
bx.add_patch(FancyBboxPatch((2, 1.5), 55, 38.5, boxstyle="round,pad=0,rounding_size=1.4", facecolor="white",
                            edgecolor="#d7d7d4", lw=0.6))
bx.text(4, 38.2, "A published record (one per dataset)", fontsize=6.5, fontweight="bold", va="top")
tree = ["files.csv            path, bytes, sha256", "datasets/<registry family>/<id>/",
        "  datacard.md        licence, route, cells", "  processed/",
        "    canonical.npz        pose", "    canonical_imu.npz    inertial",
        "    canonical_force.npz  force", "    canonical_silhouette.npz",
        "    canonical/<shard>.npz    large sets", "    canonical_eeg/<record>.npz", "    canonical_emg/<record>.npz",
        "    *_ingest_audit.csv   refusals"]
for k, t in enumerate(tree):
    bx.text(4, 33.6 - k * 2.6, t, **mono)

bx.add_patch(FancyBboxPatch((61, 1.5), 55, 38.5, boxstyle="round,pad=0,rounding_size=1.4", facecolor="white",
                            edgecolor="#d7d7d4", lw=0.6))
bx.text(63, 38.2, "A record container (moveatlas-record/1)", fontsize=6.5, fontweight="bold", va="top")
anat = ["<name>.npz   zip, opens with numpy alone", "  meta.json  header, written last",
        "  r000012/coords.npy", "  r000012/joint_mask.npy", "", "fields of every record:",
        "  subject_ns  source  task or take", "  fps (native)  n_frames",
        "  arrays and masks of the family", "  unit where the family varies"]
for k, t in enumerate(anat):
    bx.text(63, 33.2 - k * 2.85, t, **mono)

bx.add_patch(FancyBboxPatch((120, 1.5), 58, 38.5, boxstyle="round,pad=0,rounding_size=1.4", facecolor="#f7f9fc",
                            edgecolor="#c9d6e6", lw=0.6))
bx.text(122, 38.2, "One call per access case", fontsize=6.5, fontweight="bold", va="top")
code = [("import moveatlas", st.INK), ("", st.INK), ("# hosted: downloaded, sha256-verified", st.BLUE),
        ("recs, meta = moveatlas.dataset(", st.INK), ('    "daphnet").get_data()', st.INK), ("", st.INK),
        ("# recipe: route and ingestion steps", st.ORANGE), ('moveatlas.recipe("ninapro")', st.INK),
        ('moveatlas.fetch(id); moveatlas.ingest(id)', st.INK), ("", st.INK), ("# barrier: raises the documented route", "#7a7a7a"),
        ('moveatlas.dataset("tuh_eeg").get_data()', st.INK)]
for k, (t, col) in enumerate(code):
    bx.text(122, 33.2 - k * 2.6, t, family="monospace", fontsize=5.6, va="top", color=col)
st.save(fig, "Figure1")
print("ok")

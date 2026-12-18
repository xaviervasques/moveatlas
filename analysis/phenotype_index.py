"""The phenotype index of the descriptor: one row per (dataset, cell, level).

Input: the registry's free-text cell strings (docs/datasets_index.csv,
column moveatlas_cells), the access outcome table (paper/table_inventory.csv)
and the harmonized set (docs/demographics.csv).

Rules, applied in this order and recorded in the output:

1. Code-book corrections. Rows catalogued by the 2026-09-04 and 2026-09-05
   sweeps partly used a superseded code book (tremor written A2, dystonia A1,
   EMG M4, imaging M5, voice and writing M8, unnumbered class letters). They
   were corrected in the registry on 17 September 2026; the strings before
   and after, with the reasons, are in text/cell_corrections_2026-09-17.csv
   and are written to results/cell_corrections.csv.
2. Animal and cellular-model rows never enter the human cells.
3. Levels. A cell is 'primary' when the cohort was recruited for that
   phenomenology or the data label it; 'context' when the string qualifies it
   (context, proxy, normative, adjacent, prodromal, genetic, self-report, a
   class letter without a cell number); 'cohort' when it only follows from a
   range (B1-B4 written for a parkinsonian cohort).
4. Parkinsonism ranges. Bradykinesia is the defining sign of parkinsonism in
   the MDS criteria, so a B range over a parkinsonian cohort makes B2 primary
   and the other cells of the range 'cohort'. The eight-cell hyperkinetic range
   of the CODY cohorts is primary throughout: every frame carries an expert
   label for each of the eight phenomenologies.
5. B1 (rigidity) and B4 (akinesia) are primary only where the data instrument
   or label the sign (B4_LABELLED); nothing in the catalogue instruments
   rigidity, which the dated absence searches also record.
"""
import os
import re
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

CELLS = [f"A{i}" for i in range(1, 9)] + [f"B{i}" for i in range(1, 6)] + \
        [f"C{i}" for i in range(1, 4)] + [f"D{i}" for i in range(1, 8)] + [f"E{i}" for i in range(1, 8)]
NAMES = {"A1": "Tremor", "A2": "Myoclonus", "A3": "Tics", "A4": "Dystonia", "A5": "Stereotypies",
         "A6": "Athetosis", "A7": "Chorea", "A8": "Ballismus", "B1": "Rigidity", "B2": "Bradykinesia",
         "B3": "Hypokinesia", "B4": "Akinesia", "B5": "Freezing of gait", "C1": "Normal adult movement",
         "C2": "Infant and child development", "C3": "Ageing", "D1": "Epilepsy", "D2": "Ataxia",
         "D3": "Pyramidal syndromes", "D4": "Neuropathies", "D5": "Neurodevelopmental disorders",
         "D6": "Sleep disorders", "D7": "Functional movement disorders", "E1": "Endocrine",
         "E2": "Metabolic", "E3": "Diabetes-related", "E4": "Musculoskeletal", "E5": "Dermatological",
         "E6": "Iatrogenic", "E7": "Psychiatric"}
CLASSES = {"A": "Hyperkinetic", "B": "Hypokinetic", "C": "Age-conditioned normal",
           "D": "Neurological comorbidity", "E": "Systemic comorbidity"}

# Rule 1 is history: the strings below were corrected in the registry on
# 17 September 2026 (text/cell_corrections_2026-09-17.csv keeps them,
# before and after, with the reasons), so nothing is restated at indexing.
CORRECTIONS = {}
B4_LABELLED = {"accel_fluctuations", "cis_pd", "real_pd"}
ANIMAL = re.compile(r"macaque|mouse|mice|\brats?\b|MPTP|transgenic|6-OHDA|zebrafish|drosophila|HD models|PD models", re.I)
SECONDARY = re.compile(r"context|proxy|normative|adjacent|prodromal|genetic|self-report|socle", re.I)
CODE = re.compile(r"\b([A-E])([1-8])(?:\s*[-–]\s*([A-E])?([1-8]))?(?![0-9])")
PARKINSONIAN = re.compile(r"\bPD\b|parkins|atypical|prodromal|MSA|PSP|levodopa|dbs", re.I)


def strip_parens(s):
    depth, out = 0, []
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif depth == 0:
            out.append(ch)
    return "".join(out)


def split_outside(text, seps):
    depth, cur, out = 0, [], []
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        if ch in seps and depth == 0:
            out.append("".join(cur)); cur = []
        else:
            cur.append(ch)
    out.append("".join(cur))
    return [x.strip() for x in out if x.strip()]


def parse(ds, text, title):
    rows = []
    for seg in split_outside(text, ";,"):
        if re.fullmatch(r"(M\d+[^A-E]*\s*)+", seg) or (re.search(r"\bM\d", seg) and not CODE.search(seg)):
            continue
        for m in CODE.finditer(seg):
            k1, n1, k2, n2 = m.group(1), int(m.group(2)), m.group(3), m.group(4)
            if n2 is None:
                cells, is_range = [f"{k1}{n1}"], False
            else:
                cells, is_range = [f"{k1}{i}" for i in range(n1, int(n2) + 1)], True
            for cell in cells:
                words = SECONDARY.findall(seg)
                if cell[0] == "C":
                    words = [w for w in words if w.lower() not in ("normative",)]
                secondary = bool(words)
                if secondary:
                    level = "context"
                elif is_range and k1 == "B":
                    level = "primary" if cell == "B2" else "cohort"
                elif is_range and k1 == "A" and ds.startswith("cody"):
                    level = "primary"
                elif is_range:
                    level = "cohort"
                else:
                    level = "primary"
                if cell == "B1" and level == "primary":
                    level = "cohort"
                if cell == "B4" and not secondary:
                    level = "primary" if ds in B4_LABELLED else "cohort"
                rows.append((cell, level))
    best = {}
    rank = {"primary": 0, "cohort": 1, "context": 2}
    for cell, level in rows:
        if cell not in best or rank[level] < rank[best[cell]]:
            best[cell] = level
    return best


HPO = {"A1": "HP:0001337", "A2": "HP:0001336", "A3": "HP:0100033", "A4": "HP:0001332", "A5": "HP:0000733",
       "A6": "HP:0002305", "A7": "HP:0002072", "A8": "HP:0100248", "B1": "HP:0002063", "B2": "HP:0002067",
       "B3": "HP:0002375", "B4": "HP:0002304", "B5": "HP:0031825"}


def main():
    reg = c.registry()
    inv = pd.read_csv(c.up("table_inventory.csv"))
    dem = pd.read_csv(c.up("demographics_public.csv"))
    harm = dict(zip(dem.dataset_id, dem.n_subjects_canonical))
    inv = inv.set_index("dataset_id")
    corr_rows, rows = [], []
    for _, r in reg.iterrows():
        text = str(r.moveatlas_cells) if pd.notna(r.moveatlas_cells) else ""
        if r.id in CORRECTIONS:
            new, why = CORRECTIONS[r.id]
            corr_rows.append(dict(dataset=r.id, registry_string=text, index_string=new, reason=why))
            text = new
        animal = r.family == "animal" or bool(ANIMAL.search(str(r.title) + " " + text))
        acc = inv.loc[r.id] if r.id in inv.index else None
        base = dict(dataset=r.id, registry_family=r.family, title=r.title,
                    access_case=None if acc is None else acc.access_case,
                    final_outcome=None if acc is None else acc.final_outcome,
                    harmonized=r.id in harm,
                    namespaced_subjects=int(harm[r.id]) if r.id in harm else 0,
                    animal=animal)
        cells = {} if animal else parse(r.id, text, r.title)
        if not cells:
            rows.append(dict(base, cell=None, level=None))
        for cell, level in cells.items():
            rows.append(dict(base, cell=cell, level=level))
    # the corrections of rule 1 were written into the registry itself on
    # 17 September 2026 (CORRECTIONS is empty since); the table keeps the
    # strings as they were before, from the frozen record in text/
    if not corr_rows:
        corr_rows = pd.read_csv(c.up("cell_corrections_2026-09-17.csv")).to_dict("records")
    idx = pd.DataFrame(rows)
    idx.to_csv(c.out("phenotype_index.csv"), index=False)
    pd.DataFrame(corr_rows).to_csv(c.out("cell_corrections.csv"), index=False)

    human = idx[~idx.animal & idx.cell.notna()]
    summ = []
    for cell in CELLS:
        h = human[human.cell == cell]
        p = h[h.level == "primary"]
        ph = p[p.harmonized]
        prog = ph.dataset.map(lambda d: "cody" if d.startswith("cody") else d)
        subj_by_prog = ph.assign(prog=prog).groupby("prog").namespaced_subjects.sum()
        summ.append(dict(
            cell=cell, name=NAMES[cell], cls=CLASSES[cell[0]],
            catalogued_primary=p.dataset.nunique(),
            catalogued_cohort=h[h.level == "cohort"].dataset.nunique(),
            catalogued_context=h[h.level == "context"].dataset.nunique(),
            primary_hosted=int((p.access_case == "hosted").sum()),
            primary_recipe=int((p.access_case == "recipe").sum()),
            primary_barrier=int((p.access_case == "barrier").sum()),
            harmonized_primary=ph.dataset.nunique(),
            harmonized_programmes=int(prog.nunique()),
            namespaced_subjects=int(ph.namespaced_subjects.sum()),
            largest_programme=subj_by_prog.idxmax() if len(subj_by_prog) else "",
            largest_share=round(float(subj_by_prog.max() / subj_by_prog.sum()), 3) if len(subj_by_prog) and subj_by_prog.sum() else None,
            harmonized_datasets=";".join(sorted(ph.dataset)),
            hpo_anchors=HPO.get(cell, ""),
        ))
    s = pd.DataFrame(summ)
    s.to_csv(c.out("cell_summary.csv"), index=False)
    pd.set_option("display.width", 250)
    print(s.drop(columns=["harmonized_datasets"]).to_string())
    print("human catalogued datasets with >=1 cell:", human.dataset.nunique(),
          "| animal/model rows:", idx[idx.animal].dataset.nunique(),
          "| no cell:", idx[idx.cell.isna() & ~idx.animal].dataset.nunique())


if __name__ == "__main__":
    main()

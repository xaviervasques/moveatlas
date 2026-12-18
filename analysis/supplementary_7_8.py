"""Supplementary Tables 7 and 8 of the descriptor, from the outputs of geometry_time.py.

Table 7: segment-length consistency of three-dimensional pose per dataset (results/numbers_v6.json,
key geometry.per_dataset). Table 8: time alignment of co-recorded families per dataset and pair of
families (results/geometry/time_alignment.csv). Run after geometry_time.py summary.
Outputs: results/tables/S7_geometry.csv and results/tables/S8_time_alignment.csv."""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def table7():
    g = json.load(open(c.out("numbers_v6.json")))["geometry"]
    fixed = set(g["fixed_length_sources"])
    rows = [{"Dataset": ds,
             "Skeleton": "fixed segment lengths" if ds in fixed else "measured joint centres",
             "3D records measured": v["n"],
             "Thigh-length CV, median": v["cv_median"],
             "Left/right thigh ratio, median": v["lr_median"],
             "Records within both bands (%)": v["pass_pct"]}
            for ds, v in sorted(g["per_dataset"].items())]
    pd.DataFrame(rows).to_csv(c.out("tables", "S7_geometry.csv"), index=False)
    return len(rows)


def table8():
    t = pd.read_csv(c.out("geometry", "time_alignment.csv"))
    t["Dataset"] = [a if a == b else f"{a} / {b}" for a, b in zip(t.source_a, t.source_b)]
    t["Families"] = t.family_a + " - " + t.family_b
    rows = []
    for (ds, fam), d in t.groupby(["Dataset", "Families"], sort=True):
        rows.append({"Dataset": ds, "Families": fam, "Pairs": len(d),
                     "Within tolerance": int((d.verdict == "agree").sum()),
                     "Median |difference| (s)": round(float(d.abs_diff_s.median()), 3),
                     "Maximum |difference| (s)": round(float(d.abs_diff_s.max()), 3)})
    pd.DataFrame(rows).to_csv(c.out("tables", "S8_time_alignment.csv"), index=False)
    return len(rows)


if __name__ == "__main__":
    print("Supplementary Table 7:", table7(), "datasets; Supplementary Table 8:", table8(), "rows")

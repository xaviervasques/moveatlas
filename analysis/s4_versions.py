"""Adds the publication date of each record's current version to
Supplementary Table 4 (v6, new; resolves the dates of the records re-issued
after the inertial corrections). Reads results/zenodo_versions_v6.json, written
by zenodo_versions.py from the public Zenodo API. Also rewrites the internal phrase "owner ruling 2026-09-01" in the quoted
registry strings of Supplementary Table 2 as "adjudication of 1 September
2026", the event it refers to (Methods, Phenotype index). Run after
tables.py."""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def main():
    v = json.load(open(c.out("zenodo_versions_v6.json")))
    p = c.out("tables", "S5_records.csv")
    s4 = pd.read_csv(p)
    s4["Current version"] = s4.Dataset.map(lambda d: (v.get(d) or {}).get("publication_date") or "")
    missing = s4[s4["Current version"] == ""].Dataset.tolist()
    s4.to_csv(p, index=False)
    p2 = c.out("tables", "S4_corrections.csv")
    s2 = pd.read_csv(p2)
    for col in s2.columns:
        s2[col] = s2[col].astype(str).str.replace("owner ruling 2026-09-01", "adjudication of 1 September 2026", regex=False)
    s2.to_csv(p2, index=False)
    print("version dates", len(s4) - len(missing), "of", len(s4), "missing", missing)


if __name__ == "__main__":
    main()

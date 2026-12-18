"""Demographic reporting, classified (v6, new; internal review item M6.2).

The v5 counts of age and sex statements (48 and 35 of 59) counted every
non-empty statement, including processing notes, namespace notes, inclusion
criteria and age at onset. text/demographics_classified_v6.csv classifies the
statement of each harmonized dataset, read against the quoted text of
Supplementary Table 6, as numeric (a value, a range, a mean or counts),
descriptor_only (a population description without a value) or not_reported,
with the reason for every statement that is not counted. This script checks
that the classification covers exactly the datasets of Supplementary Table 6,
adds the two classified columns to that table (run it after tables.py),
and writes the counts to results/numbers_v6.json under "demographics"."""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def main():
    cls = pd.read_csv(c.up("demographics_classified.csv"))
    s6p = c.out("tables", "S2_harmonized.csv")
    s6 = pd.read_csv(s6p)
    assert set(cls.dataset) == set(s6.Dataset), "classification and Supplementary Table 6 differ"
    s6 = s6.drop(columns=[x for x in ("Age (classified)", "Sex (classified)") if x in s6.columns])
    m = cls.set_index("dataset")
    label = {"numeric": "value reported", "descriptor_only": "description only", "not_reported": "not reported"}
    s6["Age (classified)"] = s6.Dataset.map(lambda d: label[m.loc[d, "age"]])
    s6["Sex (classified)"] = s6.Dataset.map(lambda d: label[m.loc[d, "sex"]])
    # statements whose registry text held processing notes are replaced by the population statement alone
    clean = pd.read_csv(c.up("demographics_statements.csv"))
    col = {"age": "Age statement (source)", "sex": "Sex statement (source)"}
    for r in clean.itertuples():
        s6.loc[s6.Dataset == r.dataset, col[r.field]] = r.statement
    s6.to_csv(s6p, index=False)
    p = c.out("numbers_v6.json")
    num = json.load(open(p)) if os.path.exists(p) else {}
    num["demographics"] = {
        "datasets": int(len(cls)),
        "age_numeric": int((cls.age == "numeric").sum()),
        "age_descriptor_only": int((cls.age == "descriptor_only").sum()),
        "age_not_reported": int((cls.age == "not_reported").sum()),
        "sex_numeric": int((cls.sex == "numeric").sum()),
        "sex_not_reported": int((cls.sex == "not_reported").sum()),
        "both_numeric": int(((cls.age == "numeric") & (cls.sex == "numeric")).sum()),
        "not_counted_with_reason": {r.dataset: r.reason for r in cls.itertuples() if isinstance(r.reason, str)},
    }
    json.dump(num, open(p, "w"), indent=1)
    print({k: v for k, v in num["demographics"].items() if k != "not_counted_with_reason"})


if __name__ == "__main__":
    main()

"""Compact inputs for the figure and table builders: distinct subjects per
family and source, records and hours per source, the concatenated screens,
and the metadata of the published records (from export/zenodo_staging)."""
import glob, json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c

rows, subj, owner = [], [], {}
for fam, p in c.MANIFESTS.items():
    m = pd.read_csv(c.rp(p), low_memory=False)
    m["dataset"] = m.source.map(lambda s: c.SOURCE_TO_ID.get(s, s))
    fps = pd.to_numeric(m.fps, errors="coerce")
    m["hours"] = (m.n_frames / fps).where(fps > 0) / 3600.0
    g = m.groupby("dataset").agg(records=("subject_ns", "size"), subjects=("subject_ns", "nunique"),
                                 hours=("hours", "sum"), fps_unknown=("hours", lambda h: int(h.isna().sum())),
                                 fps_min=("fps", "min"), fps_max=("fps", "max"))
    g["family"] = fam
    rows.append(g.reset_index())
    s = m[["dataset", "subject_ns"]].drop_duplicates(); s["family"] = fam
    subj.append(s)
    # subject_ns -> the dataset that owns it in this family's manifest. The
    # screens name a row by the directory that holds its container; the CODY
    # adult pose records (cody_1) are held in the record of cody_3.
    one = s.groupby("subject_ns").dataset.agg(lambda x: x.iloc[0] if x.nunique() == 1 else None)
    owner[fam] = (set(s.dataset), one.dropna().to_dict())
pd.concat(rows).to_csv(c.out("records_by_source.csv"), index=False)
pd.concat(subj).to_csv(c.out("subjects.csv"), index=False)

for fam in ("imu", "force", "eeg", "emg", "pose"):
    fs = sorted(glob.glob(c.out("screen", fam, "*.csv")))
    if not fs:
        continue
    d = pd.concat([pd.read_csv(f, low_memory=False) for f in fs], ignore_index=True)
    known, by_subject = owner[fam]
    stray = ~d.dataset.isin(known)
    if stray.any():
        new = d.loc[stray, "subject_ns"].map(by_subject)
        d.loc[new.dropna().index, "dataset"] = new.dropna()
        print(fam, "screen rows named by their manifest dataset:", int(new.notna().sum()),
              "unresolved:", sorted(d[~d.dataset.isin(known)].dataset.unique()))
    d.to_csv(c.out("screen_%s.csv.gz" % fam), index=False)

meta = {}
for d in sorted(glob.glob(c.rp("export", "zenodo_staging", "*", "metadata.json"))):
    ds = os.path.basename(os.path.dirname(d))
    try:
        j = json.load(open(d))
    except Exception:
        continue
    md = j.get("metadata", j)
    meta[ds] = {k: md.get(k) for k in ("title", "creators", "license", "publication_date", "version",
                                        "related_identifiers", "keywords", "upload_type")}
    meta[ds]["description_head"] = (md.get("description") or "")[:600]
if meta:  # without the staging tree the file of the freeze is kept
    json.dump(meta, open(c.out("zenodo_meta.json"), "w"), indent=1)
print(len(meta), "staging metadata;", "done")

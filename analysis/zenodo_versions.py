"""Version and publication dates of the published MoveAtlas records (v6, new).

Reads the record ids of upstream/table_records.csv and asks the public Zenodo
records API (https://zenodo.org/api/records/<id>, no account, no token) for
each record's version, publication date, creation date and the id of the
latest version of its concept. Writes results/zenodo_versions_v6.json, which
tables.py adds to Supplementary Table 4 and the text quotes for the dates
of the re-issued versions. Run once per freeze; the answers are cached in the
output and --offline reuses them."""
import json
import sys
import time
import urllib.request

import pandas as pd

import common as c

OUTP = c.out("zenodo_versions_v6.json")


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "moveatlas-descriptor"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def get_retry(url, tries=4):
    for k in range(tries):
        try:
            return get(url)
        except Exception as e:  # noqa: BLE001 - network: retry, then report
            err = e
            time.sleep(5 * (k + 1))
    raise err


def main():
    if "--offline" in sys.argv:
        print("offline: kept", OUTP)
        return
    import os
    res = json.load(open(OUTP)) if os.path.exists(OUTP) else {}
    tr = pd.read_csv(c.up("table_records.csv"))
    for _, r in tr.iterrows():
        rid = str(r.zenodo_record).strip()
        if res.get(r.dataset_id, {}).get("record") == rid:
            continue
        d = get_retry(f"https://zenodo.org/api/records/{rid}")
        md, ver = d.get("metadata", {}), d.get("versions", {})
        res[r.dataset_id] = {"record": rid, "doi": d.get("doi"), "conceptdoi": d.get("conceptdoi"),
                             "version": md.get("version"), "publication_date": md.get("publication_date"),
                             "created": (d.get("created") or "")[:10], "version_index": ver.get("index"),
                             "is_latest": ver.get("is_latest")}
        json.dump(res, open(OUTP, "w"), indent=1)
        print(r.dataset_id, res[r.dataset_id]["publication_date"], res[r.dataset_id]["created"],
              res[r.dataset_id]["version_index"], res[r.dataset_id]["is_latest"], flush=True)
        time.sleep(0.5)
    print("records", len(res))


if __name__ == "__main__":
    main()

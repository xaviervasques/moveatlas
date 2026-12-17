# The MoveAtlas record container: moveatlas-record/1

In use since 8 September 2026. Reference implementation: moveatlas/records.py (save, load, load_any, equal).

## Why

A record must open without running any code that a downloaded file could carry, which
excludes Python pickles. The format therefore (1) holds exactly the same content after
it is written and read again, (2) opens without MoveAtlas, with numpy alone, and (3) can
hold one record or many in one file.

## Shape

One ZIP file per container, extension .npz so numpy users can open it:

    <name>.npz
      meta.json                the header (below)
      signal.npy               one .npy member per array, kind "record"
      r000012/coords.npy       arrays of record 12, kind "list"
      streams.0.signal.npy     an array nested inside metadata

meta.json:

    {"format": "moveatlas-record/1",
     "kind": "record" | "list",
     "meta": {...}                       kind record
     "records": [{...}, ...],            kind list
     "n_records": N,                     kind list
    }

Each record dict is the canonical contract of its family
(configs/canonical_<family>.yaml, docs/MANIFEST_SCHEMA.md) with every
ndarray, at any depth, replaced by the token {"$npy": "<member path>"}
and written as a .npy member (np.lib.format, allow_pickle=False).
Top-level arrays keep plain member names (signal.npy); nested ones are
named by their dotted path (streams.0.signal.npy). The key "$npy" is
reserved. Scalars are plain JSON (numpy scalars are converted; tuples
become lists). A `_arrays` list of member paths is kept in each record
dict for inspection. meta.json is written LAST so a truncated file is
detectable (missing member).

Two files written from the same records have the same bytes (since 17 September 2026:
every member carries the same fixed date), so a rebuilt dataset can be compared with the
published one by SHA-256. `records.save()` also accepts an iterable of records and writes
them one at a time.

Compression: deflate (zipfile.ZIP_DEFLATED); typical ratios observed
on 2026-09-08: IMU 10x (daphnet 222 MB -> 22 MB), force 3x, pose and
silhouette 1.2-1.7x, EEG 1.1-1.8x.

## Reading without MoveAtlas

    import json, zipfile, numpy as np
    z = zipfile.ZipFile("record.npz")
    header = json.loads(z.read("meta.json"))
    sig = np.load(z.open("signal.npy"))       # or np.load("record.npz")["signal"]

np.load("record.npz") lists every .npy member (and errors only if you
access "meta.json" through it - read that member with zipfile).

## Reading with MoveAtlas

    from moveatlas import records
    rec = records.load("record.npz")           # dict, arrays as numpy
    recs = records.load("canonical_imu.npz")   # list of dicts
    records.equal(a, b)                        # strict round-trip check

## What the format refuses

- Object arrays (TypeError).
- Values that are neither an array nor JSON, such as sets or custom classes.

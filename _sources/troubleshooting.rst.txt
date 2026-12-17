Troubleshooting
===============

This page lists the error messages by situation, with their first words so that you can
find yours. If a message does not tell you what to do next, `open an issue
<https://github.com/xaviervasques/moveatlas/issues>`_ with its full text.

Installing and running a script
-------------------------------

**"name 'moveatlas' is not defined"** (``NameError``)
   The script does not start with ``import moveatlas``. This happens when one block of a
   page is copied without the blocks above it. Every example page starts with its complete
   script: copy that one.

**"No module named 'moveatlas'"** (``ModuleNotFoundError``)
   The environment that runs the script is not the one where MoveAtlas is installed.
   Activate it (``conda activate moveatlas``), then check with ``moveatlas --version``.

**The script runs but shows nothing**
   A script shows only what you ask it to show. Use ``print(...)`` for a table, and finish
   with ``plt.show()`` for a figure.

**"No module named 'matplotlib'"** (or ``sklearn``, ``scipy``, ``pyreadr``, ``mne``)
   These packages are needed by the figures and by some examples only:
   ``pip install matplotlib scikit-learn scipy pyreadr mne``.

Loading a dataset
-----------------

**"... is a documented access barrier, not a download"** (``AccessError``)
   The dataset needs a human step: an application, a signed agreement,
   a registration with review. The message carries the route on record
   and the data card; ``moveatlas info <id>`` prints both. Once you hold
   the data, put it under ``<store>/datasets/<family>/<id>/raw/`` and the
   card names the ingestion script.

**"... is not ingested on this machine: run ..."** (``FileNotFoundError``)
   A recipe dataset with nothing harmonized here yet. Run
   ``moveatlas.fetch(id)`` then ``moveatlas.ingest(id)``; when the recipe
   is not in the library, the message names the repository script to run
   instead (see *RecipeIsScript* below).

**"... holds files, not canonical records: ..."** (``FileNotFoundError``)
   The published record carries tables, archives or documents, which is
   what that dataset is. ``ds.files()`` lists them; ``ds.path(name)``
   downloads one, verifies it and returns a local path. Read a table with
   pandas, an archive with ``zipfile``, an ``.npz`` container with
   ``moveatlas.records.load()``.

**"... is hosted but no canonical container is under .../processed/"**
   The dataset is served from a record but nothing is listed for it, and
   nothing is on this machine: no network, or a record table older than
   the release. Check ``moveatlas info <id>`` for the record's DOI and
   your connection.

**"unknown dataset '...'; known: ..."** (``KeyError``)
   A typo in the id. ``moveatlas list`` prints every id; ids are the
   lower-case snake-case names of the catalogue.

**"... carries (...), not '...'"** (``ValueError``)
   The ``modality=`` you asked for is not one of the streams that
   dataset holds; the message lists them.

Downloading from a record
-------------------------

**"record needs network: connect, or point MOVEATLAS_REPO at ..."** (``OfflineError``)
   The record is not in the cache and the network is unreachable after
   the retries. Connect and run the same call again.

**"sha256 mismatch for ..."** (``IOError``)
   A downloaded file did not match the record's manifest. It was removed,
   not served; run again. If it repeats, the record is damaged: report
   it with the file name.

**"the record manifest carries no sha256 for this file"** (``IOError``)
   The record's own ``files.csv`` lacks a digest, so the download cannot
   be verified and is refused. Report the record as malformed.

**"... has no published MoveAtlas record in this release's table"**
   The package's records table does not list the dataset: the dataset is
   recipe or barrier tier, or your package predates the record. Upgrade
   the package or use the recipe.

Fetching and ingesting a recipe
-------------------------------

**"...: the fetch step is not in the library yet. From a clone of the repository ..."** (``RecipeIsScript``)
   The dataset was harmonized by a repository script not ported to the
   library. The message is the exact command line to run from a clone,
   plus what the origin requires first (an account, an agreement, a
   size). ``moveatlas.recipe(id)`` prints the same before you start.

**"...: the host answers clients with a browser challenge ..."** (``ManualDownload``)
   The origin host (figshare, as of 2026-09-15) serves a bot challenge to
   programs. The message names the URL, the exact path to save the file
   at, its size and md5. Save it in a browser and run the same ``fetch()``
   again: the file is verified, and ``ingest()`` can run.

**"...: md5 mismatch after download"** (``FetchError``)
   The origin served bytes that do not match its own listing. The file
   was removed; run again. A repeat means the origin changed the file:
   check the source's page and the data card's journal.

**"...: no IMU.zip under raw/; run moveatlas.fetch(...) first"** (``FileNotFoundError``)
   ``ingest()`` before ``fetch()``; run the fetch.

**"curl is not installed; figshare refuses python's TLS stack"** (``FetchError``)
   Install curl (it ships with macOS and Windows 10+; ``apt install curl``
   elsewhere).

**"... is hosted: moveatlas.dataset(...).get_data() downloads it ...; no recipe needed"** (``NoRecipe``)
   You asked for a recipe of a hosted dataset that has none in the
   library: just call ``get_data()``.

Where things are
----------------

**"MoveAtlas record store not found"** or an empty store
   A pip-installed package keeps everything under ``~/.moveatlas/store``
   (``moveatlas where`` prints it). ``$MOVEATLAS_STORE`` moves it;
   ``$MOVEATLAS_REPO`` points at a repository checkout that already holds
   harmonized data; ``$MOVEATLAS_CACHE`` moves the record download cache.

**"datasets_index.csv not found; set MOVEATLAS_REPO ..."**
   The registry snapshot is missing from the package: a broken install.
   ``pip install --force-reinstall git+https://github.com/xaviervasques/moveatlas.git``.

**"...: not a moveatlas-record/1 container (no meta.json)"** (``ValueError``)
   The ``.npz`` you opened is not a MoveAtlas record container (a raw
   numpy archive, or a file from another tool). Records are written by
   ``moveatlas.records.save()``; legacy ``.pkl`` records are read through
   ``moveatlas.records.load_any()`` with a deprecation warning.

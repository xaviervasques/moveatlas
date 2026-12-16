# -*- coding: utf-8 -*-
"""
Data management: the record store
=================================

Where does the data come from? ``get_data()`` looks in the local store
first, then in the dataset's published Zenodo record, which it downloads
once, verifies against the record's sha256 manifest and caches. This
example looks at the local side.
"""
import os

from moveatlas.store import LocalStore

store = LocalStore()
# the root is a local path on whichever machine ran the build; print
# only that it resolved, never the path itself
print("store root resolved:", os.path.isdir(store.root))

# %%
# ``MOVEATLAS_REPO`` overrides the root when the package is installed
# outside the repository:

print("override via MOVEATLAS_REPO:",
      os.environ.get("MOVEATLAS_REPO", "(not set, auto-detected)"))

# %%
# The store hands out verified paths and can check a sha256 manifest;
# a missing record is a clear error naming the ingestion recipe to run,
# never a silent empty result.

try:
    store.path("datasets/pose/nonexistent/processed/canonical.npz")
except FileNotFoundError as e:
    # the message names the local root, so show only its first sentence
    print("FileNotFoundError:", str(e).split(" (root")[0])

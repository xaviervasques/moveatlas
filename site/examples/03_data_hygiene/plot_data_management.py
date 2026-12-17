# -*- coding: utf-8 -*-
"""
Where the data are stored
=========================

``get_data()`` looks in the local store first, then in the Zenodo record of
the dataset. It downloads a file once, checks it against its SHA-256 digest
and keeps it. This example looks at the local side.
"""
import os

from moveatlas.store import LocalStore

store = LocalStore()
print("store root resolved:", os.path.isdir(store.root))

# %%
# ``MOVEATLAS_REPO`` overrides the root when the package is installed
# outside the repository:

print("override via MOVEATLAS_REPO:",
      os.environ.get("MOVEATLAS_REPO", "(not set, auto-detected)"))

# %%
# A record that is not there raises an error that says what to run; the
# result is never silently empty.

try:
    store.path("datasets/pose/nonexistent/processed/canonical.npz")
except FileNotFoundError as e:
    # the message names the local root, so show only its first sentence
    print("FileNotFoundError:", str(e).split(" (root")[0])

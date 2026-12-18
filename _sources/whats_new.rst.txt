Release notes
=============

What changed for the users of MoveAtlas, most recent first.

December 2026
-------------

**Version 0.1.1** (18 December 2026), archived on Zenodo
(`10.5281/zenodo.25395195 <https://doi.org/10.5281/zenodo.25395195>`__).
The repository carries the analyses of the data descriptor:
the scripts that compute its numbers, tables and figures, the tables of the freeze they read, and
their results (``analysis/``, see its README). The package is unchanged.

**Version 0.1.0** (18 December 2026), the first numbered release of the package, archived on Zenodo
(`10.5281/zenodo.25377271 <https://doi.org/10.5281/zenodo.25377271>`__).

**Data**

- The catalogue counts |n_catalogued| datasets. Twelve are new, on metabolic disease,
  diabetes, skin disease and psychiatric disorders.
- Fourteen harmonized datasets are now served in one call: 13 motion-capture datasets and
  SeizeIT2 (EEG and EMG during epileptic seizures). |n_published_records| records are
  published on Zenodo.
- Release 2 of the corpus has its own DOI; see :doc:`cite`.

**Package**

- More signals can be loaded: the pose of ``gait120``, the EMG and force of
  ``stroke_gait_vancriekinge``, the silhouettes of ``cody_3``
  (``get_data(modality=...)``).
- Asking for a few subjects of ``nonan_gaitprint`` or ``nonan_gaitprint_young`` downloads
  their files only.
- ``to_frame`` accepts recordings without a known sampling rate and indexes them by frame.
- ``plot_skeleton`` draws recordings from video the right way up by default.

**Website**

- The :doc:`user_guide` shows the output and the figure of every block of code.
- Every example has its complete script to copy at the top of its page.
- The :doc:`taxonomy` page links each clinical sign to the Human Phenotype Ontology and
  lists the signs without open data; :doc:`statistics` gives age and sex for the
  |n_harmonized| harmonized datasets.

November 2026
-------------

- 13 open motion-capture datasets harmonized.
- The :doc:`movement_gallery` shows animated synthetic movements, sign by sign.

September 2026
--------------

- First harmonized datasets published on Zenodo, with ``moveatlas.dataset(id).get_data()``
  to load them.
- ``moveatlas.fetch`` and ``moveatlas.ingest`` rebuild a dataset from its original source;
  ``moveatlas.recipe`` says what it needs.
- Records are stored in a format that numpy alone can open.
- Corrections to the data: 404 AMASS records rebuilt, whose skeletons were distorted;
  samples lost by the force insoles of ``weargait_pd`` marked as missing; frame rates added
  to ``remap_open`` and ``li_taati``.

August 2026
-----------

- First version of the package: the catalogue, the access cases, ``to_frame``, the plotting
  functions and the splits by subject.
- First version of this website.

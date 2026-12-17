Submit a new dataset
====================

MoveAtlas grows with the datasets its users tell us about. One line is enough to start;
the rest can be done together.

Tell us about a dataset
-----------------------

`Open an issue <https://github.com/xaviervasques/moveatlas/issues>`_ with the name of the
dataset, its link and, if you know it, its licence. We check it, catalogue it and give it
its own page. Corrections to an existing page are just as welcome.

Add your own data
-----------------

1. **Deposit the data openly.** Use Zenodo or another repository that gives a DOI, with an
   explicit licence (CC0 or CC BY 4.0 if you can). An openly licensed dataset can be served
   in one call; any other is catalogued with its access route.
2. **Describe it.** Open an issue with the link, the number of subjects, the sensors, the
   sampling rate and units, and the article to cite.
3. **Write the adapter, if you wish to see it harmonized.** It is one small Python file: a
   class derived from ``moveatlas.datasets.base.BaseDataset`` whose ``_load`` method turns
   your format into the common one (``configs/canonical_*.yaml``). The files of
   ``moveatlas/datasets/`` are good starting points.
4. **Open a pull request** with the adapter, the data card and a test. Your contribution is
   credited.

What we check
-------------

- **The licence**: its exact terms, where they are written and the date we read them go on
  the dataset page.
- **Privacy**: no image in which a patient can be recognized is ever hosted or shown. Joint
  positions, outlines and tables of features can be.

What we never do
----------------

We do not redistribute data whose licence forbids it, go around an access control, or serve
a dataset that its authors have withdrawn. These datasets are described with their access
route.

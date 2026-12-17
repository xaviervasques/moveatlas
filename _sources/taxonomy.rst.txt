Taxonomy
========

Every dataset of the catalogue carries codes, for example ``B2, D3; M2``: the clinical
signs or the context it covers, then the kinds of recording it holds. This page defines
them. The clinical signs are linked to the terms of the Human Phenotype Ontology (HPO).

The codes
---------

- **A, hyperkinetic (A1-A8)**: tremor, myoclonus, tics, dystonia,
  stereotypies, athetosis, chorea, ballismus. Open data are the scarcest here.
- **B, hypokinetic (B1-B5)**: rigidity, bradykinesia, hypokinesia,
  akinesia, freezing of gait.
- **C, normal movement (C1-C3)**: adults, infants and older people, the
  reference for every sign.
- **D, neurological comorbidity (D1-D7)** and **E, systemic comorbidity
  (E1-E7)**: conditions that change movement or accompany a disorder.
- **M, kind of data (M1-M12)**: from pose and inertial signals to clinical
  scales.

A dataset counts in every code it covers. Animal
datasets (mouse, rat and macaque models) are described on their own pages and are not
counted in these human codes. An empty cell means that the dated searches found no open
dataset; the table further down lists them.

Cell table
----------

.. raw:: html
   :file: _generated/taxonomy_cells.html

Confirmed absences
------------------

Cells where dated searches of the repositories and the literature found no open dataset.
The `search protocol
<https://github.com/xaviervasques/moveatlas/blob/main/docs/search_protocol.md>`_ gives the
terms and the dates. A cell leaves this list when a dataset is found.

.. raw:: html
   :file: _generated/absences.html

Access-barriers casebook
------------------------

Cases in which data described as available could not be obtained or used as described. The
`casebook
<https://github.com/xaviervasques/moveatlas/blob/main/docs/ACCESS_BARRIERS_CASES.md>`_ gives
the evidence of each:

.. include:: _generated/barriers_cases.rst

See also :doc:`statistics` for the number of datasets per code and
:doc:`dataset_summary` for the codes of each dataset.

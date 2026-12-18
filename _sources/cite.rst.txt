Citation
========

1. **Always cite the source dataset papers** of every dataset you use.
   Every data card carries its publications with ready BibTeX (use the
   copy button on any code block).
2. **Cite the MoveAtlas corpus** when you use its harmonized records. One
   record, with its own DOI, stands for the whole release and links to the
   |n_published_records| dataset records: release 2
   (`10.5281/zenodo.25151547 <https://doi.org/10.5281/zenodo.25151547>`__);
   the concept DOI
   (`10.5281/zenodo.22810707 <https://doi.org/10.5281/zenodo.22810707>`__)
   always resolves to the latest release. Each dataset page gives the DOI
   of its own record:

.. code-block:: bibtex

   @misc{moveatlas_corpus,
     author    = {Vasques, Xavier},
     title     = {MoveAtlas harmonized corpus, release 2},
     version   = {2.0},
     year      = {2026},
     publisher = {Zenodo},
     doi       = {10.5281/zenodo.25151547},
   }

3. **Cite the article** that describes MoveAtlas. It is not published yet; this entry
   will be replaced by the final reference:

.. code-block:: bibtex

   @unpublished{moveatlas_article,
     author = {Vasques, Xavier and Oullier, Olivier and Cif, Laura},
     title  = {A phenotype-indexed catalogue and harmonized corpus of normal
               and disordered movement recordings},
     year   = {2026},
     note   = {Manuscript in preparation},
   }

4. **Cite the MoveAtlas software** when you use the Python package:
   version 0.1.0
   (`10.5281/zenodo.25377271 <https://doi.org/10.5281/zenodo.25377271>`__);
   the concept DOI
   (`10.5281/zenodo.25377270 <https://doi.org/10.5281/zenodo.25377270>`__)
   always resolves to the latest version:

.. code-block:: bibtex

   @software{moveatlas,
     author  = {Vasques, Xavier},
     title   = {MoveAtlas: the open atlas of movement data, human and animal},
     version = {0.1.0},
     year    = {2026},
     publisher = {Zenodo},
     doi     = {10.5281/zenodo.25377271},
     url     = {https://github.com/xaviervasques/moveatlas},
   }

APA style:

.. code-block:: text

   Vasques, X., Oullier, O., & Cif, L. (2026). A phenotype-indexed catalogue
   and harmonized corpus of normal and disordered movement recordings
   [Manuscript in preparation].

   Vasques, X. (2026). MoveAtlas harmonized corpus, release 2
   (Version 2.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25151547

   Vasques, X. (2026). MoveAtlas: The open atlas of movement data,
   human and animal (Version 0.1.0) [Computer software]. Zenodo.
   https://doi.org/10.5281/zenodo.25377271

Published with MoveAtlas?
-------------------------

Open an issue on the `repository
<https://github.com/xaviervasques/moveatlas/issues>`_ to tell us about your
paper; papers that use MoveAtlas will be listed on this page.

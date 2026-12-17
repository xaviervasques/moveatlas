Getting started
===============

MoveAtlas is a Python package over a catalogue of movement datasets. This page installs
it and loads a first dataset.

Install
-------

Work in a separate environment, so that MoveAtlas does not change the packages of your
other projects. MoveAtlas needs Python 3.9 or later.

.. tab-set::

   .. tab-item:: conda or miniforge

      .. code-block:: bash

         conda create -n moveatlas python=3.11
         conda activate moveatlas
         pip install git+https://github.com/xaviervasques/moveatlas.git
         pip install matplotlib                    # for the figures

   .. tab-item:: venv, macOS and Linux

      .. code-block:: bash

         python3 -m venv moveatlas-env
         source moveatlas-env/bin/activate
         pip install git+https://github.com/xaviervasques/moveatlas.git
         pip install matplotlib                    # for the figures

   .. tab-item:: venv, Windows

      .. code-block:: powershell

         python -m venv moveatlas-env
         moveatlas-env\Scripts\Activate.ps1
         pip install git+https://github.com/xaviervasques/moveatlas.git
         pip install matplotlib                    # for the figures

Activate the environment again each time you open a terminal. ``pip`` needs ``git`` to
install from GitHub; without it, use
``pip install https://github.com/xaviervasques/moveatlas/archive/refs/heads/main.zip``.
For the examples of the :doc:`gallery <auto_examples/index>`, also run
``pip install scikit-learn scipy``; a few of them need ``pyreadr`` or ``mne``.

Check the installation:

.. code-block:: bash

   moveatlas --version
   moveatlas list                   # every dataset, with its access case
   moveatlas info modys_video       # one dataset: licence, record, access

A first script
--------------

Copy this block into a file, for example ``test.py``, and run ``python test.py``:

.. literalinclude:: _static/guide/quickstart.py
   :language: python

It prints the beginning of the catalogue, of the dataset and of one record, then opens a
figure:

.. literalinclude:: _static/guide/quickstart.txt
   :language: none
   :class: ma-output
   :caption: Output

.. image:: _static/guide/quickstart.png
   :alt: One frame of the first record drawn as a skeleton
   :class: only-light

.. image:: _static/guide/quickstart_dark.png
   :alt: One frame of the first record drawn as a skeleton
   :class: only-dark

.. note::

   A script shows only what you ask it to show: ``print(...)`` for a table, ``plt.show()``
   for a figure. In a notebook, the value of the last line of a cell appears by itself.

What happened
-------------

``modys_video`` is **hosted**: ``get_data()`` downloaded its record from Zenodo (2.8 MB),
checked every file against its SHA-256 digest and kept it in a local cache, so that the
second call needs no network. ``records`` holds one dictionary per recording and ``meta``
one row per recording.

The other kinds of signal (wearable sensors, EMG, force, silhouettes, EEG) load in the same
way; :doc:`modalities` shows what they look like and :doc:`user_guide` lists the fields.

Where the data lives
--------------------

Everything the package downloads or builds goes to one directory, the
**store**:

.. code-block:: bash

   moveatlas where                  # ~/.moveatlas/store by default

- ``$MOVEATLAS_STORE`` moves it (a big disk, a shared mount);
- ``$MOVEATLAS_CACHE`` moves the download cache of the hosted records.

The store is laid out like the repository, ``datasets/<family>/<id>/``
with ``raw/`` and ``processed/`` inside, so a dataset built on one
machine is a directory you can copy to another.

The three access cases
----------------------

Not every catalogued dataset can be served: licences differ. The registry
says which case applies and the package enforces it; the
:doc:`user guide <user_guide>` walks one complete example of each.

.. list-table::
   :header-rows: 1
   :widths: 14 46 40

   * - case
     - what it means
     - what you do
   * - hosted
     - the licence allows redistribution; MoveAtlas serves a verified
       record
     - ``moveatlas.dataset(id).get_data()``
   * - recipe
     - the licence does not allow redistribution; the origin host serves the raw data and MoveAtlas
       harmonizes it locally
     - ``moveatlas.fetch(id)``, ``moveatlas.ingest(id)``, then
       ``get_data()``
   * - barrier
     - access needs a human step (an application, a signed agreement); the
       route is documented
     - ``get_data()`` raises the route; follow it, then the card says how
       to ingest

Next
----

- :doc:`user_guide`: the full tutorial, with the output of every step.
- :doc:`auto_examples/index`: worked examples, each to copy or download.
- :doc:`datasets/index`: every dataset's card, licence and access route.
- :doc:`api`: the reference.

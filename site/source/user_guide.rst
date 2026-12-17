User guide
==========

This guide goes from an empty machine to a first evaluation. Every block is followed
by what it prints or draws: the outputs on this page were produced by running the code
shown. Within a section the blocks follow each other, so run them in order, in the same
notebook or in the same file.

Prepare your environment
------------------------

Work in a separate environment, so that MoveAtlas does not change the packages of your
other projects. With conda or miniforge (the last line is for the figures and the models):

.. code-block:: bash

   conda create -n moveatlas python=3.11
   conda activate moveatlas
   pip install git+https://github.com/xaviervasques/moveatlas.git
   pip install matplotlib scikit-learn scipy

:doc:`getting_started` gives the same with ``venv`` and explains how to check the
installation.

.. tip::

   In a notebook, the value of the last line of a cell is shown. In a file run with
   ``python my_script.py`` nothing is shown unless you ask: use ``print(...)`` for a
   table and ``plt.show()`` for a figure, as the blocks below do.

Find a dataset
--------------

The catalogue is a list of entries that pandas turns into a table. Here is how many
datasets each family holds, for each access case:

.. literalinclude:: _static/guide/catalogue_1_table.py
   :language: python

.. literalinclude:: _static/guide/catalogue_1_table.txt
   :language: none
   :class: ma-output
   :caption: Output

Each dataset carries the codes of the clinical signs it covers; the :doc:`taxonomy`
page defines them. To list the wearable-sensor datasets on tremor that load in one
call:

.. literalinclude:: _static/guide/catalogue_2_filter.py
   :language: python

.. literalinclude:: _static/guide/catalogue_2_filter.txt
   :language: none
   :class: ma-output
   :caption: Output

The :doc:`dataset_summary` page offers the same search in your browser, without any
installation.

Load a hosted dataset
---------------------

*Hosted* means that the licence allows sharing, and that MoveAtlas serves the dataset
from its own Zenodo record. One call downloads it, checks every file against its SHA-256
digest and keeps it in a local cache. ``modys_video`` weighs 2.8 MB:

.. literalinclude:: _static/guide/hosted_1_load.py
   :language: python

.. literalinclude:: _static/guide/hosted_1_load.txt
   :language: none
   :class: ma-output
   :caption: Output

``records`` is a list with one record per recording. ``meta`` is a pandas table with one
row per record. Two things to know about this dataset, both written on its
:doc:`page <datasets/modys_video>`: its source gives no frame rate, so ``fps`` is empty,
and it numbers the videos, not the people, so these 94 identifiers are videos of 34
children and young adults.

Look inside a record
^^^^^^^^^^^^^^^^^^^^

A record is a Python dictionary: the signal, the masks that say which values are valid,
and what is known of the recording.

.. literalinclude:: _static/guide/hosted_2_record.py
   :language: python

.. literalinclude:: _static/guide/hosted_2_record.txt
   :language: none
   :class: ma-output
   :caption: Output

Here ``coords`` holds 501 frames of 15 joints.

As a table
^^^^^^^^^^

``moveatlas.to_frame`` turns any record into a pandas table, with one row per sample. A
value that the source does not provide is ``NaN``, never zero:

.. literalinclude:: _static/guide/hosted_3_frame.py
   :language: python

.. literalinclude:: _static/guide/hosted_3_frame.txt
   :language: none
   :class: ma-output
   :caption: Output

As a figure
^^^^^^^^^^^

.. literalinclude:: _static/guide/hosted_4_plot.py
   :language: python

.. image:: _static/guide/hosted_4_plot.png
   :alt: Four frames of the first record drawn as skeletons
   :class: only-light

.. image:: _static/guide/hosted_4_plot_dark.png
   :alt: Four frames of the first record drawn as skeletons
   :class: only-dark

To load a few subjects only: ``ds.get_data(subjects=["modys:001", "modys:002"])``. Some
large datasets are stored on Zenodo as one archive, which is then downloaded whole the
first time; the Zenodo record linked on the page of the dataset gives its size. When it holds several kinds of
signal, choose one: ``get_data(modality="emg")``.

Datasets made of tables
-----------------------

Some hosted datasets are a clinical table, a file of features or an archive, not
recordings. Every dataset can list its files and give you the path of each, downloaded
and verified:

.. literalinclude:: _static/guide/tables_1_csv.py
   :language: python

.. literalinclude:: _static/guide/tables_1_csv.txt
   :language: none
   :class: ma-output
   :caption: Output

On the command line: ``moveatlas files alameda_tremor``, then
``moveatlas get alameda_tremor ALAMEDA_PD_tremor_dataset.csv``.

Rebuild a dataset from its source
---------------------------------

*Recipe* means that you obtain the raw data from the original host, and that MoveAtlas
harmonizes them on your machine. ``moveatlas.recipe`` says what a dataset needs before
you start:

.. literalinclude:: _static/guide/recipe_1_info.py
   :language: python

.. literalinclude:: _static/guide/recipe_1_info.txt
   :language: none
   :class: ma-output
   :caption: Output

``fog_star`` offers both ways. To rebuild it from its source (a download of 120 MB):

.. code-block:: python

   moveatlas.fetch("fog_star")       # download from the original host
   moveatlas.ingest("fog_star")      # harmonize on this machine

Then load it like any other dataset (without these two lines, the same call downloads
30 MB from MoveAtlas):

.. literalinclude:: _static/guide/recipe_2_load.py
   :language: python

.. literalinclude:: _static/guide/recipe_2_load.txt
   :language: none
   :class: ma-output
   :caption: Output

These are recordings of wearable sensors, with a sampling rate, so the table is indexed
by time in seconds:

.. literalinclude:: _static/guide/recipe_3_plot.py
   :language: python

.. literalinclude:: _static/guide/recipe_3_plot.txt
   :language: none
   :class: ma-output
   :caption: Output

.. image:: _static/guide/recipe_3_plot.png
   :alt: Accelerometer and gyroscope of the lower back over fifteen seconds
   :width: 100%
   :class: only-light

.. image:: _static/guide/recipe_3_plot_dark.png
   :alt: Accelerometer and gyroscope of the lower back over fifteen seconds
   :width: 100%
   :class: only-dark

``moveatlas.recipe(id)`` gives one of three answers:

- **library**: ``fetch`` and ``ingest`` do everything, as here;
- **script**: the dataset is harmonized by a script of the
  `code repository <https://github.com/xaviervasques/moveatlas>`_. The answer gives the
  commands to run from a clone of it, and what the host asks for first;
- **none**: the dataset is hosted, or its access needs a human step.

Some hosts refuse programs. ``fetch`` then gives you the address, the place where to save
the file and its expected size: download it in your browser, and run ``fetch`` again.

When access needs a human step
------------------------------

*Barrier* means an application, a signed agreement or a registration that only you can
complete. The package tells you the route:

.. literalinclude:: _static/guide/barrier_1_error.py
   :language: python

.. literalinclude:: _static/guide/barrier_1_error.txt
   :language: none
   :class: ma-output
   :caption: Output

Once you hold the data, the data card named at the end says where to place them.

Analyse and learn from the data
-------------------------------

Two recordings of the same person look alike. If one is used to train a model and the
other to test it, the score is too good. MoveAtlas therefore splits by subject, never by
recording. This example separates stroke survivors from able-bodied adults on their
gait (a download of 234 MB):

.. literalinclude:: _static/guide/learn_1_splits.py
   :language: python

.. literalinclude:: _static/guide/learn_1_splits.txt
   :language: none
   :class: ma-output
   :caption: Output

Cut the recordings into windows of two seconds, each with its label and its subject:

.. literalinclude:: _static/guide/learn_2_windows.py
   :language: python

.. literalinclude:: _static/guide/learn_2_windows.txt
   :language: none
   :class: ma-output
   :caption: Output

Then compare simple models. ``baseline_pipelines`` provides two, and a reference that
always answers the most frequent class; any scikit-learn pipeline can take their place:

.. literalinclude:: _static/guide/learn_3_scores.py
   :language: python

.. literalinclude:: _static/guide/learn_3_scores.txt
   :language: none
   :class: ma-output
   :caption: Output

.. literalinclude:: _static/guide/learn_4_plot.py
   :language: python

.. image:: _static/guide/learn_4_plot.png
   :alt: Balanced accuracy of each model on each fold
   :width: 100%
   :class: only-light

.. image:: _static/guide/learn_4_plot_dark.png
   :alt: Balanced accuracy of each model on each fold
   :width: 100%
   :class: only-dark

Balanced accuracy is 0.5 at chance level. Such a score says that the two groups differ in
these recordings; it does not say why. Age, walking speed or the recording conditions may
differ between the groups too: check them in ``meta`` and on the dataset page before
drawing a clinical conclusion. The :doc:`gallery <auto_examples/index>` continues with
complete studies.

The record format
-----------------

A record is saved in an ``.npz`` file that numpy alone can open. Every family shares
these keys:

- ``subject_ns``: the subject, written ``source:subject``, so that one person keeps the
  same identifier everywhere;
- ``task`` or ``take``, ``source``, ``fps`` and ``n_frames``.

Each family then has its signal and its masks:

.. list-table::
   :header-rows: 1
   :widths: 14 30 56

   * - family
     - signal
     - masks and units
   * - pose
     - ``coords`` (T, 15, 2 or 3)
     - ``joint_mask`` (15), ``valid_mask`` (T, 15); 15 joints common to every source
   * - imu
     - ``signal`` (T, L, 9)
     - ``location_ids`` (L), ``channel_mask`` (L, 9), ``sample_valid`` (T, L); g, deg/s, uT
   * - emg
     - ``signal`` (T, C)
     - one entry per channel with its muscle; mV where the source gives the unit
   * - force
     - ``force`` (T, 2, S)
     - ``sensor_mask``; newtons, per foot
   * - silhouette
     - ``contour`` (T, 64, 2)
     - outline of 64 points per frame; the video itself is never included
   * - eeg
     - ``signal`` (T, C)
     - channel names, reference and unit as recorded

T is the number of samples, L the number of sensors, C the number of channels and S the
number of force sensors. Nothing is resampled, filtered or guessed: a missing value is
marked as missing, and an undocumented unit is recorded as unknown.
:doc:`modalities` shows real records of each family.

When something fails
--------------------

Error messages say what to do next: the access route, the recipe to run or the file to
save. :doc:`troubleshooting` lists them by situation. If a message does not help you,
`open an issue <https://github.com/xaviervasques/moveatlas/issues>`_ with its text.

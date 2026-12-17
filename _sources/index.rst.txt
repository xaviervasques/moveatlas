MoveAtlas
=========

**The open atlas of movement data, human and animal.** MoveAtlas gathers the
recordings of movement that researchers have made public, describes them in one
catalogue, and serves them in one format through one Python package.

**What it contains.** |n_catalogued| datasets (|n_human| human, |n_animal| animal):

- movement disorders, **hypokinetic** (bradykinesia, rigidity, freezing of gait, as in
  Parkinson's disease) and **hyperkinetic** (tremor, dystonia, chorea, myoclonus, tics,
  stereotypies), as well as ataxia, spasticity and gait after a stroke;
- **normal movement** in infants, adults and older people, as a reference;
- video pose, wearable sensors, motion capture, force plates, EMG and EEG, and also deep
  brain recordings, imaging, genetics, voice, handwriting and clinical scales.

|n_harmonized| of these datasets are harmonized: |n_records| records and |n_hours| hours
of signal in the same format, |n_served_datasets| of them ready to load in one call.

**What you can do with it.** Find data by sign, disease, sensor or licence; know how to
obtain them; load them as pandas tables; plot and compare recordings; extract features;
train and test machine-learning models with splits that keep each person on one side.

**Who it is for.** Clinicians and researchers who look for data on a sign or a disease,
data scientists and engineers who develop methods, teachers and students.

.. raw:: html

   <div class="ma-chips">
   <span class="ma-chip">v0.1.0.dev0</span>
   <span class="ma-chip">BSD-3-Clause</span>
   <a class="ma-chip" href="whats_new.html"><b>What's new</b></a>
   </div>

.. grid:: 2
   :gutter: 2

   .. grid-item::

      .. button-ref:: dataset_summary
         :color: primary
         :expand:

         Browse the atlas

   .. grid-item::

      .. button-ref:: submit_dataset
         :color: secondary
         :outline:
         :expand:

         Contribute a dataset

.. raw:: html
   :file: _generated/hero_stats.html

.. image:: _static/catalogue_glance.png
   :alt: Number of datasets per kind of data, and hours of harmonized signal
   :width: 100%
   :class: only-light

.. image:: _static/catalogue_glance_dark.png
   :alt: Number of datasets per kind of data, and hours of harmonized signal
   :width: 100%
   :class: only-dark

Six kinds of harmonized signal
------------------------------

Each picture below is a real recording.

.. raw:: html
   :file: _generated/family_cards.html

.. image:: _static/sample_pose.png
   :alt: Real canonical gait skeletons, able-bodied and stroke, from the Van Criekinge dataset
   :width: 100%
   :class: only-light

.. image:: _static/sample_pose_dark.png
   :alt: Real canonical gait skeletons, able-bodied and stroke, from the Van Criekinge dataset
   :width: 100%
   :class: only-dark

Find your path
--------------

.. grid:: 2 2 4 4
   :gutter: 2

   .. grid-item-card:: Browse
      :link: dataset_summary
      :link-type: doc

      The table of all |n_catalogued| datasets: filter, sort, export, and
      see at once which ones load in one call.

   .. grid-item-card:: Learn
      :link: modalities
      :link-type: doc

      What each kind of signal looks like, on real records. The
      :doc:`taxonomy` page defines the clinical codes.

   .. grid-item-card:: Analyze
      :link: auto_examples/index
      :link-type: doc

      Worked examples on real data, each to copy or to download as a
      script or a notebook. Full :doc:`API reference <api>`.

   .. grid-item-card:: Contribute
      :link: submit_dataset
      :link-type: doc

      Tell us about a dataset, or add yours: the steps, and what is
      checked before it enters.

Quickstart
----------

.. literalinclude:: _static/guide/hosted_1_load.py
   :language: python

.. literalinclude:: _static/guide/hosted_1_load.txt
   :language: none
   :class: ma-output
   :caption: Output

The :doc:`user_guide` continues from here, with every output and figure.

Two ways in: browse the data first (:doc:`statistics`, :doc:`dataset_summary`,
:doc:`modalities`, :doc:`taxonomy`, the :doc:`dataset pages <datasets/index>`), or start
with the package (:doc:`getting_started`, then the :doc:`user_guide`).

Why MoveAtlas
-------------

Recordings of movement are scattered across dozens of repositories, in different formats
and under different licences. Many methods are tested on one small group, sometimes with
the same person in the training and in the test set, so it is hard to know what holds
elsewhere. MoveAtlas gives one description and one format per kind of signal, says for
each dataset how it can be obtained, and provides splits by subject. Where no open data
exist for a sign, the :doc:`taxonomy` page says so.

Data provenance
---------------

Every dataset keeps its name, its licence and its references. They come from these
repositories:

.. raw:: html
   :file: _generated/provenance.html

Core team
---------

MoveAtlas is founded and owned by Institut du Neurone. Contributions are
listed in the `repository <https://github.com/xaviervasques/moveatlas>`_.

Citation
--------

Cite the articles of the datasets that you use, and MoveAtlas; see :doc:`cite`.

Disclaimer and contact
----------------------

MoveAtlas is an open-science project. It is a research resource, not a medical device.
Data whose licence forbids redistribution are described here, never redistributed. To
ask a question or report an error, `open an issue
<https://github.com/xaviervasques/moveatlas/issues>`_.

.. toctree::
   :hidden:

   statistics
   dataset_summary
   modalities
   taxonomy
   movement_gallery
   datasets/index
   getting_started
   user_guide
   troubleshooting
   auto_examples/index
   submit_dataset
   api
   cite
   whats_new

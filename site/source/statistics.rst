Corpus statistics
=================

The numbers of this page are counted from the harmonized records, not copied from
articles. A record is one recording: a trial, a night or a period of wear, depending on
the kind of signal. The hours are the number of samples divided by the sampling rate.

The harmonized corpus at a glance
---------------------------------

.. raw:: html
   :file: _generated/corpus_stats.html

.. image:: _static/corpus_overview.png
   :alt: Hours and records per family
   :width: 100%
   :class: only-light

.. image:: _static/corpus_overview_dark.png
   :alt: Hours and records per family
   :width: 100%
   :class: only-dark

How to read these numbers
-------------------------

- **pose** has many records and few hours: trials of motion capture or
  video last from seconds to minutes. Most of the subjects come from
  large datasets of everyday actions.
- **imu** dominates the hours: wearable studies record days of free
  living per subject (weeks-long accelerometry in the ageing and
  Parkinson cohorts).
- **emg** and **eeg** hours are driven by long recordings (whole-night
  polysomnography, hours-long freezing-of-gait protocols) rather than by
  record counts.
- **force** is trial-shaped (a footstep pair per record), hence many
  records, few hours; **silhouette** is the smallest family today.
- These figures cover the |n_harmonized| harmonized datasets. A dataset
  with several kinds of signal counts in each of them, so the counts per
  family add up to more. The full catalogue holds |n_catalogued|
  datasets; see :doc:`dataset_summary`.
- **What is downloadable**: |n_served_records| of the |n_records| records
  (|n_served_datasets| datasets) are served from the |n_published_records|
  published MoveAtlas records; |n_recipe_records| (|n_recipe_datasets|
  datasets, mostly large collections of healthy 3D motion and clinical sets
  whose licence forbids sharing) are not redistributed; obtain them from
  their original host, see the :doc:`user_guide`.
- Every number on this page is about human data. The |n_animal| animal
  datasets (mouse, rat and macaque models) are not counted here.

What a record looks like
------------------------

.. image:: _static/sample_pose.png
   :alt: Real canonical gait skeletons
   :width: 100%
   :class: only-light

.. image:: _static/sample_pose_dark.png
   :alt: Real canonical gait skeletons
   :width: 100%
   :class: only-dark

.. image:: _static/sample_signals.png
   :alt: Real EMG and IMU snippets
   :width: 100%
   :class: only-light

.. image:: _static/sample_signals_dark.png
   :alt: Real EMG and IMU snippets
   :width: 100%
   :class: only-dark

Record durations
----------------

.. image:: _static/duration_distributions.png
   :alt: Record-duration histograms per family
   :width: 100%
   :class: only-light

.. image:: _static/duration_distributions_dark.png
   :alt: Record-duration histograms per family
   :width: 100%
   :class: only-dark

Pose records last a few seconds (trials). IMU records are either short
trials or many hours of daily life. EMG and EEG mix short trials with
whole sessions and whole nights. Most force records are pairs of
footsteps of less than a second.

Modalities by symptom
---------------------

The number of datasets for each clinical sign and each kind of data
(hyperkinetic A1-A8, hypokinetic B1-B5; the :doc:`taxonomy` page defines
the codes). A dataset counts in every cell it covers, at any level: a cohort recruited for the
sign, or one where the sign only follows from the diagnosis or serves as
context. The parenthesized number is the open-access subset. A count here
therefore does not mean that the sign itself was recorded: no open dataset
records akinesia as its primary target, for instance. The
:doc:`taxonomy` page lists the cells without open data at the primary
level. Human datasets only; animal models never enter these cells.

.. raw:: html
   :file: _generated/matrix_symptoms.html

Modalities by healthy context and comorbidity
---------------------------------------------

The same table for normal movement by age (C) and for the neurological
and systemic comorbidities (D, E).

.. raw:: html
   :file: _generated/matrix_context.html

Subjects with several modalities
--------------------------------

Datasets whose harmonized records hold two or more kinds of signal for
the same subjects.

.. raw:: html
   :file: _generated/multimodal_subjects.html

Interventions and state labels
------------------------------

Datasets that compare states: with and without a drug, with and without
deep brain stimulation, or the arms of a treatment trial. The evidence
for each is in ``docs/interventions.csv``.

.. raw:: html
   :file: _generated/interventions.html

Taxonomy coverage
-----------------

.. image:: _static/taxonomy_coverage.png
   :alt: Datasets per taxonomy cell
   :width: 100%
   :class: only-light

.. image:: _static/taxonomy_coverage_dark.png
   :alt: Datasets per taxonomy cell
   :width: 100%
   :class: only-dark

Bradykinesia and normal adult movement have the most datasets; tics,
stereotypies and athetosis have the fewest. In the harmonized corpus, myoclonus, tics and ballismus are
represented only by the CODY cohorts (Zenodo, CC BY 4.0).

Signal usability (validity masks)
---------------------------------

The share of each record that is usable signal, from the masks stored
with the data: valid joints in each frame (pose), detected frames
(silhouette), valid samples and channels (IMU), sensors present (force),
channels not declared bad (EEG), and values present (EMG). The largest
datasets are measured on a random sample, as the Sampled column says.

.. raw:: html
   :file: _generated/mask_stats.html

Demographics coverage
---------------------

.. raw:: html
   :file: _generated/demographics.html

Age and sex per harmonized dataset
----------------------------------

What each source says about its participants, taken from the publication
or the page of the dataset. "Not reported by source" means that the source
does not say. The last column names the table of age and sex by subject,
when the dataset has one.

.. raw:: html
   :file: _generated/demographics_sources.html

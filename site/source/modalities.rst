Modalities
==========

What each kind of signal looks like, on real records. Six kinds are
harmonized, each in one format: original sampling rate, masks that mark
the missing values, units as stated by the source. The catalogue also
covers six other kinds of data (invasive electrophysiology, imaging,
genetics, histology and transcriptomics, voice and handwriting, clinical
scales), described at the bottom of this page.

Pose
----

3D optical mocap and video-derived 2D keypoints, mapped to a 15-joint
canonical skeleton with per-frame, per-joint validity masks.
|n_pose_datasets| datasets, |n_pose_records| records.

.. image:: _static/sample_pose.png
   :alt: Real canonical gait skeletons
   :width: 100%
   :class: only-light

.. image:: _static/sample_pose_dark.png
   :alt: Real canonical gait skeletons
   :width: 100%
   :class: only-dark

IMU
---

Wearable inertial sensing on a 14-location body grid (acc/gyro/mag
slots, per-channel masks): protocol trials and multi-day free living.
|n_imu_datasets| datasets, |n_imu_records| records.

.. image:: _static/modality_imu.png
   :alt: Real lower-back acceleration during walking
   :width: 100%
   :class: only-light

.. image:: _static/modality_imu_dark.png
   :alt: Real lower-back acceleration during walking
   :width: 100%
   :class: only-dark

EMG
---

Surface electromyography with a variable channel table naming each
muscle and side (marked unknown when the source does not say). |n_emg_datasets| datasets, |n_emg_records| records; a raw 2 kHz
recording:

.. image:: _static/modality_emg.png
   :alt: Real tibialis anterior EMG during walking
   :width: 100%
   :class: only-light

.. image:: _static/modality_emg_dark.png
   :alt: Real tibialis anterior EMG during walking
   :width: 100%
   :class: only-dark

EEG
---

Scalp EEG during movement protocols and sleep, harmonized with channel
sites and units from the source headers. |n_eeg_datasets| datasets,
|n_eeg_records| records.

.. image:: _static/modality_eeg.png
   :alt: Real scalp EEG channels
   :width: 100%
   :class: only-light

.. image:: _static/modality_eeg_dark.png
   :alt: Real scalp EEG channels
   :width: 100%
   :class: only-dark

Force
-----

Ground-reaction forces: instrumented insoles (8 sensors + total per
foot) and lab force plates. |n_force_datasets| datasets,
|n_force_records| records.

.. image:: _static/modality_force.png
   :alt: Real vertical ground-reaction forces, both feet
   :width: 100%
   :class: only-light

.. image:: _static/modality_force_dark.png
   :alt: Real vertical ground-reaction forces, both feet
   :width: 100%
   :class: only-dark

Silhouette
----------

Privacy-preserving body contours (64 boundary points per frame) with
per-frame detection masks, a form of clinical video that can be shared.
|n_silhouette_datasets| datasets, |n_silhouette_records| records.

.. image:: _static/modality_silhouette.png
   :alt: Real walking silhouette contours
   :width: 100%
   :class: only-light

.. image:: _static/modality_silhouette_dark.png
   :alt: Real walking silhouette contours
   :width: 100%
   :class: only-dark

The catalogue beyond the signal families
----------------------------------------

The six kinds of data below are catalogued with their licence and access
route, but not harmonized. They help to relate movement to the brain, to
genes and to clinical scores. The section "Beyond movement signals" of the
:doc:`examples <auto_examples/index>` explores some of them.

Invasive electrophysiology (LFP / ECoG)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Catalogued, not harmonized: deep-brain LFP from dystonia patients
(:doc:`datasets/oxford_dystonia_lfp`, 14.7 GB, the only open dystonia LFP
our search found), subthalamic LFP with MEG in
Parkinson (:doc:`datasets/pd_meg_stn_lfp_ds004998`, 162 GB), and
polysomnography with pallidal/thalamic LFP across five sleep disorders
(:doc:`datasets/beijing_sleep_lfp`, application-gated). The Merk and
Neumann ECoG+LFP decoding testbed is listed as a tool.

MRI and imaging
~~~~~~~~~~~~~~~

Structural MRI cohorts as anatomical references:
:doc:`datasets/ixi_mri` (600 healthy adults 20-86),
:doc:`datasets/camcan` (700 subjects 18-88, MRI+MEG, documented
barrier) and the deep NINDS cohort :doc:`datasets/pdbp` (documented
barrier).

Genetics
~~~~~~~~

Movement-disorder gene panels and genotype-phenotype references:
:doc:`datasets/panelapp` (gene panels reviewed by experts),
:doc:`datasets/clinvar` (variant summaries for movement genes),
:doc:`datasets/hpo` (the Human Phenotype Ontology),
:doc:`datasets/mdsgene` (reference only) and the questionnaire+genetics
cohort :doc:`datasets/foxinsight` (documented barrier).

Histology and transcriptomics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Brain tissue and cells:
:doc:`datasets/allen_human_brain` (six-donor microarray + histology,
1.65 GB), :doc:`datasets/kamath_snpc_geo` (single-nucleus
substantia nigra, PD vs controls, 5.1 GB) and
:doc:`datasets/cellxgene_pd_multiregion` (2.1M-nucleus PD atlas).

Voice, writing and typing
~~~~~~~~~~~~~~~~~~~~~~~~~

Movement seen through everyday activities:
:doc:`datasets/uci_parkinson_voix` (voice),
:doc:`datasets/kaggle_spiral` (Archimedes spirals),
:doc:`datasets/nqmitcsxpd` and :doc:`datasets/tappy_keystroke`
(keystroke dynamics, including prodromal cohorts).

Clinical scales
~~~~~~~~~~~~~~~

Clinical scores in tables:
:doc:`datasets/clinical_scales` (NINDS common data elements),
:doc:`datasets/cdystonia` (TWSTRS over 16 weeks, three trial arms),
and the scores included in :doc:`datasets/hpo`,
:doc:`datasets/foxinsight` and :doc:`datasets/pdbp`.

Release notes
=============

In development (2026-12-16)
---------------------------

- Streams that were published but not exposed now load: the pose of ``gait120``, the EMG and force of
  ``stroke_gait_vancriekinge``, the silhouettes of ``cody_3`` (``get_data(modality=...)``).
- Asking for a few subjects of ``nonan_gaitprint``, ``nonan_gaitprint_young`` or ``gait120`` downloads their files
  only. ``to_frame`` accepts records whose source declares no sampling rate and indexes them by frame.
- The :doc:`taxonomy` page gives the HPO anchor of each phenomenological cell and lists the cells without open data
  at the primary level; the :doc:`statistics` page gives age and sex for all |n_harmonized| harmonized datasets.
- The gallery examples on hosted datasets run from the published records, without a clone of the repository.

In development (2026-12-14)
---------------------------

- Twelve datasets catalogued from the comorbidity search of 14 December 2026, for the systemic comorbidity cells
  that had none: GLUT1 deficiency gait (metabolic); two PhysioNet studies of diabetes, diabetic neuropathy gait
  kinematics, in-shoe plantar stress and an IEEE DataPort gait and ECG set (diabetes-related); Psorcast in-clinic
  validation (dermatologic); HRV-ACC, the DIAPASON actigraphy, the Androids corpus, MODMA audio and Bridge2AI-Voice
  (psychiatric). OBF-Psychiatric is now indexed to the psychiatric cell as well. They are catalogued, not
  harmonized: their dataset pages give the source and its access route. The catalogue counts |n_catalogued|
  datasets.

In development (2026-12-13)
---------------------------

- Fourteen new MoveAtlas records on Zenodo: the 13 open motion-capture datasets harmonized in November
  (ceti_age_kinematics, cmu_mocap, deepdance, horst_gait_fullbody, lencioni_gait_stairs, moore_perturbed_gait,
  notredame_noncyclic, push_recovery_perturbations, schreiber_moissenet_gait, shida_pd_gait, style100, umons_taichi,
  vanderzee_walking) and SeizeIT2 (72.3 GB, in two zip parts). They are now hosted: one call downloads them, and their
  dataset pages give the record DOI. The release counts |n_published_records| records.
- The corpus record moves to release 2 (10.5281/zenodo.25151547), which links to every dataset record; the
  :doc:`cite` page gives its BibTeX.

In development (2026-11-15)
---------------------------

- The :doc:`movement_gallery` page is back: synthetic movements of the MD_FM synthetic patient, sign by sign, each
  clip beside its level 0, organized by group and graded on the scale items it illustrates, rebuilt on the open Anny
  body model (code Apache-2.0, model data CC0 1.0). Joint positions only, generated movements only (no motion-capture
  take), released under CC BY 4.0. Its counts are read from the gallery's manifest by ``site/gen_movement_gallery.py``.

In development (2026-09-08)
---------------------------

- New :doc:`taxonomy` page: the cell table (A1-A8 hyperkinetic, B1-B5
  hypokinetic, C, D and E context lanes, M1-M12 modality codes) with
  the HPO terms mapped to each cell, the confirmed-absences ledger
  included verbatim, and the titles of the access-barrier cases. Codes
  are read from ``build_taxonomy_map.py`` and names from
  ``build_portal.py`` at build time; a disagreement fails the build.
- One number, one source: every dataset count on the site is now a
  substitution computed in ``conf.py`` from the registry
  (``docs/datasets_index.csv``) and the mask statistics
  (``docs/mask_statistics.csv``). Today they read |n_catalogued|
  catalogued (|n_human| human, |n_animal| animal), |n_harmonized|
  harmonized, |n_records| records. Dated figures in older entries
  below are kept as historical record.
- Dataset pages carry a schema.org ``Dataset`` JSON-LD block and their
  key-facts table now shows status and license, as the cards do.

In development (2026-09-01)
---------------------------

The catalogue grows from 83 to 99 datasets (the count at that date;
the live count is |n_catalogued|) and the taxonomy gets one source of
truth:

- Taxonomy adjudication: 21 rulings applied (the standing B2/B3
  rule for parkinsonian gait; modys_video recognized as
  choreoathetosis, giving athetosis its first open dataset; gaitndd's
  ALS arm corrected from ataxia to pyramidal; accel_fluctuations
  recovered as the only akinesia-cell candidate). taxonomy_map.csv is
  now emitted from the registry: drift is impossible by construction.
- tremordb clarified: ingested as an AUX velocity asset by design
  (laser-Doppler, outside the acc/gyro contract), not missing.
- 16 new catalogued datasets from a licence-verified gap search,
  including: the only open stereotypy corpora anywhere (SSBD
  annotations; Goodwin SMM accelerometry, internal-only), the first
  open dystonia MRI (OpenNeuro ds006395, CC0), pallidal single-unit
  electrophysiology with gene labels, DANDI macaque circuit
  recordings, NeuroMorpho striatal morphologies, within-subject
  levodopa ON/OFF EEG, an alcohol-responsiveness dystonia table, and
  real (non-synthetic) infant pose. Five confirmed open-data deserts
  (tics, akinesia, rigidity-as-signal, kinematic Huntington chorea,
  pharmacological-challenge kinematics) are recorded as confirmed
  absences.
- Scientific Data groundwork: conformity check against the live
  journal policies, the descriptor outline, and a licence gate in the
  release lint.

In development (2026-08-31)
---------------------------

New gallery section **Beyond the signal** (three executed examples on
real data): ECoG + STN-LFP traces and MNI electrode maps from the
Merk and Neumann grip-force testbed; movement-disorder gene expression
across one Allen donor's 946 sampled brain sites (streamed from the
raw archive, mapped on the donor's own MNI coordinates); the genetic
landscape across five signed-off PanelApp panels. No MRI appears
because none is on disk; everything shown is measured.

Site design pass, guided by the field's reference sites (scikit-learn,
MOABB, PhysioNet, MNE, the Allen Institute portals):

- Every figure now ships light and dark variants paired to the site
  theme, under the validated palette.
- The landing page shows the FULL catalogue: a 12-lane modality glance
  (invasive LFP/ECoG, MRI, genetics, histology, digital proxies and
  clinical scales are now first-class), a live stat band, six
  family cards drawn from real records, and a provenance chip row.
- The master table gained sortable columns, CSV export, a live match
  count, and two badges per row: access case and harmonization status.
  Harmonization status is measured from the canonical manifests, never
  from prose.
- Dataset pages follow one scholarly order: identity badges, key facts,
  how to load, license and access, publications with BibTeX, then the
  verbatim data card as the evidence trail. Copy buttons on all code.
- Taxonomy coverage is drawn as six named small multiples (Tremor,
  Bradykinesia, ...), replacing the cryptic cell codes.
- Corpus-count correction surfaced by the pass: the main family
  manifests already contain the datasets that also keep a dedicated
  manifest file (capture24, ltmm, pads, pd_biostamprc21,
  sixmwt_lifespan, multimodal_fog, cervical_motion), and the site's
  statistics read both, double-counting 27,147 records and ~16,500
  hours (IMU hours were literally doubled). Measured truth, each
  dataset counted once: **293,288 records / 32,764 subjects / 40,303
  hours across 40 distinct ingested datasets**. Per-dataset record
  counts in the data cards were always correct; only the family
  aggregates were inflated.

Version 0.1.0.dev0 (2026-08-28)
-------------------------------

The founding release, local-only (pre-launch).

Late-day additions (same date)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- ``moveatlas.to_frame``: any canonical record as a tidy time-indexed
  pandas DataFrame, masks rendered as NaN.
- ``moveatlas.viz``: ``plot_skeleton`` and ``plot_trace`` one-liners.
- ``physionet_gaitpdb`` adapter (VGRF insoles; cohort encoded in the
  source ids: 93 Parkinson, 72 controls).
- The example gallery grew to 24 executed pages in 7 curriculum
  sections, including split-structure visualization, a subject-level
  permutation test, and cross-pathology descriptive studies.
- Subject-filtered shard loading: asking for 3 subjects reads 3 files.
- Data-card correction: the cdystonia table is a gzip-compressed R save
  file mislabeled ``.sav`` by its host; read with ``pyreadr``.

Enhancements
~~~~~~~~~~~~

- The ``moveatlas`` package exists: registry over 83 catalogued datasets,
  four enforced access cases (51 hosted / 17 recipe / 12 barrier /
  3 local_only), BSD-3-Clause.
- Pilot dataset adapters: ``nonan_gaitprint`` (41 older adults, 16-IMU),
  ``nonan_gaitprint_young`` (35 young adults, same protocol),
  ``gait120`` (multimodal identity, EMG stream, 120 subjects),
  ``cody_3`` (labels for evaluation only).
- Patient-level split primitive ``cross_patient_folds`` (leak-free by
  construction).
- This documentation site (pydata-sphinx-theme + sphinx-gallery), built
  and served locally.

API changes
~~~~~~~~~~~

- First API; everything is new.

Naming
~~~~~~

- The project was renamed from MOAMB to **MoveAtlas** on 2026-08-28
  (PyPI and trademark collision checks ruled out OpenMove; MoveAtlas is
  free and echoes the project's original working title "Atlas du
  mouvement"). Historical documents keep the old name.

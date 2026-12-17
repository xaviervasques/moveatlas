# Confirmed absences: signs and diseases without open data

Results of the dated searches of 22 August, 1, 4 and 5 September and 14 December 2026
(protocol: `docs/search_protocol.md`). "Absent" means that no public dataset was found
on the date given in Zenodo, figshare, PhysioNet, OpenNeuro, IEEE DataPort, OSF, Dryad,
institutional repositories and the 2023-2026 literature. It is a statement about what
was found, not a proof that nothing exists. A cell leaves this list when a dataset is
found: to report one, open an issue.

## Movement signs

- **A2 Myoclonus, surface EMG at 1000 Hz or more**: absent. Published polymyography
  stays in clinical archives; only figures of case reports exist.
- **A3 Tics, video**: revised on 4 September 2026. Two deposits were found and
  catalogued: MindTS-MMD (Mendeley 10.17632/kswgcms346.1, 60 children with Tourette
  syndrome, more than 120 h of annotated sessions, stated CC BY 4.0 and de-identified)
  and OSF 46vxm (data derived from video for tic detection). Their content and their
  de-identification have not been verified.
- **A5 Stereotypies**: revised on 4 September 2026. ASDPose (JAMA Netw Open 2024)
  distributes 7,352 annotated segments from 241 children as skeletons. Raw video stays
  absent, except sets under ethical restriction (SSBD, AV-ASD: identifiable minors) and
  the MMASD derivatives, whose licence is not stated.
- **A6 Athetosis and A8 Ballismus, as labelled recordings**: absent outside the
  CODY cohorts.
- **A7 Chorea, video or pose**: no public video corpus of Huntington disease. Wrist
  accelerometry (`hd_accel_jnet`) and gait force (`gaitndd`) are the open signals.
- **B1 Rigidity, measured with an instrument**: absent.
- **B4 Akinesia, as a sign of its own**: absent.
- **D7 Functional movement disorders**: revised on 5 September 2026. Two open deposits
  exist without a stated licence (`osf_fmd_eeg`, `osf_fmd_kinematics`). TIM-TREMOR, which
  had a functional tremor group, was withdrawn at its source (HTTP 410).

## Phenotypes

Searched one by one on 5 September 2026.

- **Blepharospasm**: no open EMG, video or blink recording of patients.
- **Writer's cramp and focal hand dystonia**: no open handwriting, EMG or motion-capture
  deposit; one set is available on request only.
- **Eye movements, all movement disorders**: no open recording.
- **Raw facial video** (hypomimia, tardive orofacial movements): absent, since faces
  identify patients. One set of derived facial features is open.
- **Levodopa-induced dyskinesia, wearable sensors**: nothing without an access
  agreement; `cis_pd` and `real_pd` are available through Synapse.
- **Wilson disease**: no open movement or speech signal; confirmed again on 14 December 2026.
- **Progressive supranuclear palsy, multiple system atrophy, corticobasal degeneration**:
  one open sensor deposit (`mobilityapp_atypical`, 20 PSP and 23 MSA); corticobasal
  degeneration stays without any.
- **Premanifest Huntington disease**: nothing open beyond wrist accelerometry; the
  recordings of the large cohorts are available on application.
- **Restless legs syndrome, actigraphy**: absent; scored polysomnography is open in
  `cap_sleep` (10 patients) and on application elsewhere.
- **Orthostatic tremor, palatal tremor, hemifacial spasm**: no deposit.
- **Tardive dyskinesia and akathisia**: no deposited signal.
- **Paediatric and rare genetic disorders**: no open signal for Sydenham chorea, SGCE
  myoclonus-dystonia, PRRT2 attacks, NBIA/PKAN, hand stereotypies of Rett syndrome,
  Angelman gait, ataxia-telangiectasia or generalized DYT1 dystonia.

Two phenotypes proved better served than expected: cervical dystonia, with one open
multimodal deposit after registration (`mrc_lfp_dystonia`), and spasmodic dysphonia, with an open set of
voice recordings (`svd_spasmodic_dysphonia`).

Across EBRAINS, DABI, OpenNeuro, PhysioNet, Dryad, GIN and Synapse, searched one after
the other, no signal was found for Huntington chorea or myoclonus, and Tourette signal
in DABI only, under an access agreement.

## Comorbidities

- **D6 REM sleep behaviour disorder**: no open polysomnography scored for REM sleep
  without atonia, beyond the CAP database.
- **E1 Endocrine** (thyroid tremor, hyperthyroidism, hypothyroidism, acromegaly): absent;
  confirmed on 14 December 2026. The only cell without a catalogued dataset.
- **E2 Metabolic**: revised on 14 December 2026. Inertial gait recordings in GLUT1
  deficiency syndrome exist (Zenodo 10.5281/zenodo.13885693, restricted files).
- **E3 Diabetes-related**: the absence stated in August 2026 was withdrawn on 14 December
  2026. Two PhysioNet databases, a figshare record and two Mendeley records exist; three
  of them predate the August search, which had missed them.
- **E5 Dermatological**: first searched on 14 December 2026; one eligible dataset
  (`psorcast_inclinic`). Nocturnal scratching, systemic sclerosis, epidermolysis bullosa
  and burn contracture stay absent.
- **E7 Psychiatric**: catatonia absent, confirmed on 14 December 2026. The cell is revised:
  open actigraphy and restricted voice or video-feature corpora exist.

The report of the last search is `docs/HUNT_COMORBIDITY_2026-12-14.md`.

## Imaging and genetics

- **Dopamine transporter SPECT**: none open outside PPMI, which is on application.
  No open neuromelanin MRI of Parkinson's disease on OpenNeuro.
- **Huntington disease MRI**: none open; Enroll-HD imaging is on application.
- **Essential tremor and dystonia MRI**: a few deposits on OpenNeuro.
- **Genotype and phenotype tables**: MDSGene has no export and does not allow
  redistribution; HPO, ClinVar and PanelApp can be reused.

# Confirmed public-data absences (dated searches; resource-paper material)

Negative results of the two dated hunts (P1 morning + second hunt afternoon,
2026-08-22; four parallel web sweeps: imaging/genetics, electrophysiology,
video/pose/pediatric/aging, comorbidities/histology/scales). "Absent" means: no
public dataset found by systematic search of Zenodo, Figshare, PhysioNet,
OpenNeuro, IEEE DataPort, OSF, Dryad, institutional repositories and the
2023-2026 literature, at the stated date. These absences justify the internal
production protocols and are themselves a publishable finding of the resource
paper.

## Signal-level absences (phenomenology cells)

- A2 Myoclonus EMG at capture grade (>= 1000 Hz surface EMG): NOTHING public.
  Polymyography stays in clinical archives; only case-report figures exist.
  Consequence: internal high-rate protocol is the only route.
- A3 Tics video: REVISION PENDING VERIFICATION (2026-09-04 closing
  sweep). Two candidates surfaced on generalist repositories: MindTS-MMD
  (Mendeley 10.17632/kswgcms346.1: 60 children with Tourette, >120 h of
  video+audio+text sessions, expert tic-frequency annotations, CC BY 4.0
  claimed, "de-identified" claimed) and OSF 46vxm (video-derived tic
  detection data). NEITHER is verified: for both, the de-identification
  claim and actual signal content must be checked BEFORE the paper
  claims refutation (video of minors - the SSBD ethics precedent).
  Until then the paper wording is: "one annotated pediatric corpus
  appeared in 2026 and is catalogued pending verification". The
  pre-sweep statement (all 2021-2026 tic-detection papers use private
  clinical video) still described the field accurately at its date.
- A5 Stereotypies (clinical): REVISED 2026-09-04 (closing sweep). The
  absence is REFUTED at the skeleton level: ASDPose (Dinstein lab, JAMA
  Netw Open 2024; github.com/Dinstein-Lab/ASDMotion) distributes 7,352
  manually annotated SMM segments from 241 children as OpenPose skeleton
  time-series, freely downloadable (licence verification pending; see
  datasets/pose/asdpose/datacard.md). The claim SURVIVES for raw video:
  still nothing public beyond ethics-gated sets (SSBD/SSBD+, AV-ASD:
  identifiable minors) and MMASD derivatives (licence unspecified).
  Paper wording: "no open stereotypy VIDEO corpus; an annotated skeleton
  corpus appeared in 2024 and is catalogued".
- A6 Athetosis / A8 Ballismus: zero public movement recordings anywhere; only
  the (private) CODY cohorts and feature tables from the cody-pipeline release.
- A7 Chorea video/pose: no public HD video corpus (TRACK-HD/IMAGE-HD never
  released; 2026 chorea-wearable study keeps data private). Wrist accelerometry
  (hd_accel_jnet) and gait force (gaitndd) remain the only open signals.
- B1 Rigidity, instrumented: no public dataset (MJFF refused); T8 internal
  protocol stands.
- D7 Functional movement disorders: NO public video or sensor dataset at all
  (2025 MDS review of video-based models lists none). Only proxy: TIM-TREMOR's
  functional-tremor arm (labels unverified; G0 re-admission decision pending).

## Comorbidity / systemic absences

- RBD polysomnography beyond CAP: zero open PSG with RSWA/atonia scoring
  (Mayo, Montreal, Innsbruck cohorts private). D6 stays CAP-only until the
  Beijing sleep-LFP application (121 patients, PSG+LFP, not public) succeeds.
- Wilson disease (E2), thyroid tremor (E1), tardive dyskinesia (E6), catatonia
  (E7): zero public movement datasets; only copyrighted teaching clips in
  journals.
- Diabetic neuropathy gait (E3/D4): nothing open today; Sacco-lab data never
  deposited; DFN-DS (135 diabetic subjects, in-shoe pressure) announced as
  "will be available": WATCH LIST. Chemo-induced neuropathy arm of
  clinical_gait_signals_2025 is the current best neuropathic-gait source (ND
  license flag).

## Imaging / genetics absences

- Open DAT-SPECT: none outside PPMI (application-gated). No open neuromelanin
  MRI PD set on OpenNeuro or Sci Data.
- Open Huntington MRI: none (Enroll-HD imaging application-only). Essential
  tremor and dystonia MRI on OpenNeuro: essentially absent beyond small DBS
  case series.
- Genotype-phenotype bulk: MDSGene has no export and a no-redistribution
  license; the only redistributable substrate is HPO + ClinVar + PanelApp
  (all queued).

## Standing consequences

1. Internal production protocols (T8 rigidity, high-rate myoclonus, GMA
   neonatal cohort, DBS archive) have NO public substitute: they stay on the
   critical path (plan v2, phase 0/1).
2. CODY is confirmed as a globally unique asset for A2/A3/A5/A6/A8.
3. The resource paper can claim these absences with dated, documented searches.

## Phenotype-level absences (2026-09-05 deep-dive sweep)

Finer-grained than the A-cell absences above; each verified by a
dedicated automated search pass against Zenodo/figshare/Mendeley/OSF/PhysioNet/
OpenNeuro/IEEE DataPort + the papers' own availability statements:
- BLEPHAROSPASM: no openly downloadable patient EMG/video/blink
  dataset anywhere; the npj Digit Med 2025 paper (847+179 videos,
  closed) itself states "No publicly available blepharospasm dataset
  currently exists". Nearest open item: 5 healthy-control orbicularis
  EMG sessions (Mendeley nm535v73jj).
- WRITER'S CRAMP / focal hand dystonia: no open handwriting-
  kinematics, sEMG, or mocap deposit; the Duke MovAlyzer set (21 WC)
  is corresponding-author-request only.
- OCULOMOTOR (all movement disorders): zero open eye-tracking
  recordings - PD antisaccade, PSP vertical gaze, HD saccades all
  live in papers or gated cohorts only.
- RAW FACIAL VIDEO (hypomimia, tardive orofacial): structurally
  absent (identifiable faces); the Harvard OpenFace-features CSV set
  is the only open derivative.
- UNGATED levodopa-induced-dyskinesia sensor data: none exists;
  cis_pd/real_pd (Synapse-gated) are the only dyskinesia-labeled
  sensor corpora found.
Counterpoint the same sweep produced: cervical dystonia now HAS one
open multimodal signal deposit (mrc_lfp_dystonia, CC BY-SA, login
tier) - the A1 desert has one oasis.
- WILSON'S DISEASE: no downloadable movement/speech signal anywhere
  (tremor accelerometry, gait, handwriting, oculography all searched);
  the Anhui 52-subject wearable-tremor and 110-subject speech corpora
  exist in papers only. The E2 absence above is re-confirmed at
  phenotype depth.
- PSP/MSA/CBD: one open sensor deposit now exists (mobilityapp_atypical,
  20 PSP + 23 MSA - catalogued 2026-09-05); CBD specifically remains at
  zero signal datasets; atypical-parkinsonism OCULOMOTOR remains zero.
- PREMANIFEST HD KINEMATICS: nothing open beyond the wrist accelerometry
  we hold (hd_accel_jnet); TRACK-HD/PREDICT-HD/Enroll-HD raw Q-Motor and
  eye traces are application-tier (enroll_hd_family).
- RLS ACTIGRAPHY / patient SIT: no open dataset; PLM-scored PSG exists
  open only in cap_sleep (10 patients), at scale only behind the NSRR
  DAUA (nsrr_plm_psg).
- ORTHOSTATIC TREMOR: zero deposited leg-sEMG/accelerometry (the
  13-18 Hz signature lives only in papers and one case-report video);
  PALATAL TREMOR and HEMIFACIAL SPASM likewise at zero deposits.
  Counterpoint: SPASMODIC DYSPHONIA is now the best-served focal
  dystonia - the Saarbruecken Voice Database SD subset (voice+EGG,
  CC BY, catalogued svd_spasmodic_dysphonia) is fully open.
- BROKEN AVAILABILITY STATEMENT sighting (case-11 family): the LSR
  hemifacial-spasm CNN paper (PLOS ONE 2022) declares "all data on
  GitHub"; the repo holds two notebooks and no EMG.
- TARDIVE DYSKINESIA and AKATHISIA (E6 depth): both at zero deposited
  signal; every AIMS-scored video corpus (TDtect, iRxReminder) is
  proprietary, the classic akathisia actometry predates data sharing;
  only scale-score IPD exists behind Vivli/NIMH-NDA DUAs. Open
  adjacent context: OBF-Psychiatric and PSYKOSE actigraphy
  (antipsychotic-exposed, unlabeled).
- D7 FUNCTIONAL revised 2026-09-05: two genuine open deposits exist
  (osf_fmd_eeg processed EEG; osf_fmd_kinematics limb velocity
  traces, both licence-pending) - and TIM-TREMOR, the old functional-
  tremor proxy, is now CONFIRMED WITHDRAWN at 4TU (HTTP 410): a
  catalogued dataset died at the source between our July attempt and
  today.
- PEDIATRIC/GENETIC RARE (2026-09-05 paediatric pass): SYDENHAM CHOREA
  is the cleanest absolute gap found (zero datasets, zero deposited
  recordings, zero registries with video). Also at zero open signal:
  SGCE myoclonus-dystonia, PRRT2 attack recordings, NBIA/PKAN, Rett
  hand stereotypies, Angelman gait, ataxia-telangiectasia, DYT1
  generalized dystonia. A NEW ACCESS-MODEL CLASS surfaced: the
  FAMILY-MEDIATED REGISTRY (GNAO1.org, ADCY5.org, A-T RARE-X) where
  patients/families control researcher access. CODY is independently
  confirmed (arXiv 2602.00163) as covering ADCY5- and SGCE-type
  phenotypes - the corpus's own deposit services two of these gaps.
- CROSS-REPOSITORY VERDICT (2026-09-05 cross-repository pass, seven
  repositories swept systematically): Huntington/chorea SIGNAL data is
  absent from ALL of EBRAINS/DABI/OpenNeuro/PhysioNet/Dryad/GIN/
  Synapse; myoclonus absent everywhere; Tourette signal exists in
  EXACTLY ONE place on earth (DABI 1UH3NS119844, gated); invasive
  movement-disorder ephys lives in DABI and Dryad, NOT in OpenNeuro/
  EBRAINS/GIN.

## Comorbidity pass of 2026-12-14 (the last pass before the freeze of 2026-12-14)

Full report: docs/HUNT_COMORBIDITY_2026-12-14.md. Revisions of the absences above:
- E1 endocrine: absence CONFIRMED (thyroid tremor, hyperthyroidism, hypothyroidism,
  acromegaly).
- E2 metabolic: Wilson disease absence CONFIRMED; REVISED for the cell: GLUT1
  deficiency syndrome inertial gait (Zenodo 10.5281/zenodo.13885693, restricted files).
- E3 diabetes-related: absence for diabetic neuropathy gait WITHDRAWN: PhysioNet
  in-shoe pressure and balance databases of type 2 diabetes, the Sacco figshare
  kinematics record and two Mendeley in-shoe stress records exist; three predate the
  August search. DFN-DS still unreleased: WATCH LIST.
- E5 dermatological: first searched; Psorcast In-Clinic Validation (Synapse
  syn26840742) is eligible; nocturnal scratching, systemic sclerosis, epidermolysis
  bullosa and burn contracture stay absent.
- E7 psychiatric: catatonia absence CONFIRMED; REVISED for the cell: DEPRESJON,
  PSYKOSE, HYPERAKTIV, OBF-Psychiatric, HRV-ACC (open actigraphy) and gated voice or
  video-feature corpora.
Catalogued on 2026-12-14 at the maintainer's decision (12 registry rows): glut1ds_gait (E2);
cerebral_vasoreg_diabetes, cerebral_perfusion_diabetes, sacco_dn_gait_kinematics,
manchester_plantar_stress, ieee_dpn_gait_ecg (E3); psorcast_inclinic (E5); hrv_acc_psychosis,
diapason_ssd_actigraphy, androids_depression_corpus, modma_audio, bridge2ai_voice (E7).
obf_psychiatric, already catalogued, gains E7; DEPRESJON, PSYKOSE and HYPERAKTIV are its sources
and are not catalogued separately. Left out: Mendeley 9xjbd9xnph (same study as nxfswyw7zz, content
and n not stated on the record), the Multimodal Depression Dataset (Zenodo 14052750, population not
described), DAIC-WOZ (labelled by a depression questionnaire, not a diagnosis, as GLOBEM).
Only E1 endocrine stays without a catalogued dataset.

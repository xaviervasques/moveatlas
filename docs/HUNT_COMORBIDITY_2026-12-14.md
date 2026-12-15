# MoveAtlas comorbidity cells E1, E2, E3, E5, E7: dated dataset search

Search date: 14 December 2026. Read-only web research. No data file was downloaded, no login, no registration, no terms accepted.

Method notes
- "Record page read" means the dataset landing page (or the repository's own record metadata returned by its public API) was opened and read on 14 December 2026. Datasets known only from papers or search snippets are listed separately as "not catalogued" and are not counted.
- Tools: general web search , scripted reads of record pages, Zenodo REST API (`/api/records`, query restricted to `resource_type.type:dataset`; Zenodo's index also covers Dryad records, which appear with 10.5061 DOIs), figshare REST API (`/v2/articles/search`, item_type dataset; covers figshare.com plus institutional and publisher portals such as scielo, tandf, springernature, adelaide, lboro), OSF API, Synapse REST API, Mendeley Data public API.
- Fetch failures on 14 December 2026 (recorded so they are not mistaken for absences): datasets.simula.no (TLS "unable to verify the first certificate"), nature.com and link.springer.com (redirect to login wall), figshare.com and adelaide.figshare.com HTML pages (HTTP 403; record metadata read through the figshare API instead), ojs.aaai.org (access denied), modma.lzu.edu.cn (HTTP 412), eprints.soton.ac.uk (connection reset), novaresearch.unl.pt (403).
- Eligibility applied as stated in the inclusion criteria (docs/search_protocol.md): human subjects; a movement signal or a signal carrying a motor phenomenon; population in the cell; publicly listed (gated access counts as "barrier"). Resting-state EEG, MRI, labs and questionnaires alone were not treated as carrying a motor phenomenon. Summary tables attached to articles (e.g. SciELO "Table_1.xls" figshare items) were not treated as datasets.

---

## E1 Endocrine (thyroid tremor, hyperthyroidism, other endocrine)

### Queries and repositories
- Web: "thyroid tremor OR hyperthyroidism accelerometer tremor dataset open"; "hyperthyroidism tremor accelerometry patients study data available repository"; "acromegaly OR Cushing OR hypothyroidism gait balance dataset open data zenodo figshare"; "thyroid disease voice recordings dataset public hypothyroidism speech"; "ieee-dataport OR kaggle thyroid patients tremor OR gait OR voice dataset"; "openneuro Wilson disease OR hyperthyroidism OR diabetic neuropathy OR catatonia dataset".
- Zenodo API (datasets, incl. Dryad): `hyperthyroidism OR thyrotoxicosis OR "Graves disease"` (56 hits, none with a movement signal: lab values, reviews, surgical cohorts, microbiome); `thyroid AND (tremor OR gait OR accelerometer OR movement)` (4 hits, all animal or unrelated); `hypothyroidism AND (gait OR movement OR tremor OR accelerometer)` (2 hits, animal).
- figshare API: "thyroid tremor" (13 hits), "hyperthyroidism" (30 hits): none with a movement signal (one Karger video case series of autoimmune movement disorders, not thyroid-specific).
- IEEE DataPort: "Thyroid Dataset" is synthetic tabular data (seen in search listing); no movement dataset. Mendeley: "Thyroid Dataset" 9ghrx3h5cm is tabular (search listing). PhysioNet, OpenNeuro, Kaggle, Synapse, Scientific Data, Data in Brief: no thyroid or other endocrine movement dataset surfaced.

### Candidates examined, not catalogued
- Acromegaly gait (ACROMORFO, J Endocrinol Invest 2024, 33 patients and 20 controls, 3D gait) and Dalhousie theses (motion capture plus force plate, n = 8 per group): no dataset record found; thesis records only.
- HPP-Voice (Human Phenotype Project, arXiv 2505.16490): voice recordings with hypothyroidism and hyperthyroidism labels in a general-population cohort; arXiv page has no data statement; HPP individual data are available only by application to pheno.ai (stated in a separate HPP paper). No dataset record page exists to read, and the population is a general cohort, so not catalogued.
- Bridge2AI-Voice (PhysioNet): endocrine conditions are not among its cohorts.

### Verdict E1
No eligible dataset found on 14 December 2026. The August-September 2026 absence for thyroid tremor stands and extends to hyperthyroidism, hypothyroidism and acromegaly.

---

## E2 Metabolic (Wilson disease, inborn errors with movement expression)

### Queries and repositories
- Web: "Wilson disease movement dataset gait tremor video public data"; "Wilson disease dysarthria speech recordings dataset OR handwriting dataset"; "Pompe disease OR mitochondrial myopathy OR phenylketonuria gait accelerometer dataset publicly available repository"; "GLUT1 deficiency syndrome gait inertial sensor ..."; OpenNeuro query above.
- Zenodo API (datasets, incl. Dryad): `"Wilson disease" OR "Wilson's disease"` (6 hits: clinical/lab features, omics, meta-analysis data, ATP7B genetics; none with movement); `(inborn error OR phenylketonuria OR "GLUT1" OR "mitochondrial disease" OR "lysosomal") AND (gait OR movement disorder OR accelerometer OR kinematics)` (315 hits; first 25 by relevance read; one relevant, below).
- figshare API: "Wilson disease" (30 hits, none relevant).
- PhysioNet, Mendeley, IEEE DataPort, Kaggle, Synapse, OSF: no Wilson or inborn-error movement dataset surfaced. NeuroVault holds a Wilson disease MRI collection (not a movement signal).

### Eligible dataset
1. Clinical and instrumental gait phenotyping in subjects with GLUT-1 deficiency syndrome
   - URL/DOI: https://zenodo.org/records/13885693, 10.5281/zenodo.13885693 (Zenodo, v1, published 3 October 2024)
   - Population and n: GLUT1 deficiency syndrome (an inborn error of brain glucose transport), final cohort 32 patients (13 male), plus healthy subjects; the related clinical trial (NCT05887739) and paper describe 32 matched healthy controls.
   - Signals: inertial gait analysis, trunk acceleration indices (harmonic ratio, short-time maximal Lyapunov exponent); single inertial sensor at L5 per the registered protocol.
   - Access: record public, files restricted (Zenodo access request); no file list visible.
   - Licence as stated: "Creative Commons Attribution 4.0 International"
   - Eligibility: meets the rule (body-worn inertial sensor, metabolic population, publicly listed). Catalogue as barrier.

### Candidates examined, not catalogued
- Wilson disease foot control (PMC8788568, 30 patients, Ultraflex in-shoe force): "Data available on request due to restrictions, e.g., privacy or ethical." No record.
- Wilson disease single-leg hopping (PMC8878218): no data record found.
- JHU "Neurological Signals" handwriting/speech/eye dataset (Thebaud et al., arXiv 2409.08303, groups reportedly include Wilson disease): arXiv page has no data statement or link; not publicly listed.
- Late-onset Pompe disease wearable studies (JNER 2026, npj Digit Med 2019, Sci Rep 2025): no data deposit found.

### Verdict E2
Eligible datasets exist: GLUT1-DS inertial gait (Zenodo 10.5281/zenodo.13885693, barrier). For Wilson disease specifically, no eligible dataset found on 14 December 2026 (the earlier absence stands).

---

## E3 Diabetes-related (neuropathy gait, plantar pressure, balance)

### Queries and repositories
- Web: "DFN-DS diabetic foot in-shoe plantar pressure dataset 135 subjects"; "MSSDA DFN-DS dataset github release ..."; "\"DFN-DS\" diabetic foot neuropathy dataset"; "dataset gait biomechanics diabetic peripheral neuropathy kinematics plantar pressure figshare Scientific Data" (extended); "Sacco laboratory open dataset diabetic neuropathy gait ..."; "physionet type 2 diabetes walking accelerometer gait database ..."; "physionet database diabetes OR neuropathy gait balance open access"; "\"Data in Brief\" dataset plantar pressure OR gait diabetic patients neuropathy"; "data.mendeley.com diabetic neuropathy gait OR balance OR plantar pressure dataset"; "kaggle diabetic foot plantar pressure OR gait dataset neuropathy"; "ieee-dataport diabetic peripheral neuropathy IMU plantar pressure ...".
- Zenodo API (datasets): `diabetic AND (gait OR "plantar pressure" OR insole OR posturography OR balance)` (8 hits, none with recordings); `diabetic neuropathy` (813 hits; first 25 read, none with movement recordings).
- figshare API: "diabetic neuropathy gait", "diabetic plantar pressure", "diabetes balance postural sway", "diabetic foot insole".
- Also checked: PhysioNet, Mendeley Data (public API for file lists), IEEE DataPort, arXiv, AAAI (blocked), Kaggle (no hit).

### DFN-DS status
- arXiv 2409.14154 has a single version (v1, 21 September 2024). Its HTML text still reads: "Our code and dataset DFN-DS will be available." No repository link on the arXiv page; no GitHub, Zenodo, figshare or other record named DFN-DS found. The AAAI 2025 version could not be read (access denied). Status on 14 December 2026: not released.

### Eligible datasets (record page read)
1. Cerebral Vasoregulation in Diabetes (PhysioNet)
   - URL/DOI: https://physionet.org/content/cerebral-vasoreg-diabetes/ , v1.0.0 DOI 10.13026/m40k-4758 (latest-version DOI 10.13026/c8ax-aq77); published 30 January 2020; authors Novak, Mendez.
   - Population and n: 37 type 2 diabetes, 49 controls, aged 55-75. Pedar data for 26 subjects.
   - Signals: Pedar in-shoe pressure (99 insole sensors) during a 5-minute walk; force-plate postural sway and centre of pressure during sit-to-stand; plus ECG, BP, TCD, respiration.
   - Access: open access.
   - Licence as stated: "Creative Commons Attribution 4.0 International Public License"
   - Eligibility: meets the rule (pressure and force sensors, diabetes population). Open.
2. Cerebral perfusion and cognitive decline in type 2 diabetes (PhysioNet)
   - URL/DOI: https://physionet.org/content/cerebral-perfusion-diabetes/1.0.1/ , v1.0.1 DOI 10.13026/whjz-e968 (latest-version DOI 10.13026/pgn6-6k53); v1.0.1 published 5 August 2022 (v1.0.0 20 January 2021); authors Novak, Quispe, Saunders.
   - Population and n: 70 type 2 diabetes, 70 controls, aged 50-85. Neuropathy status not reported on the page.
   - Signals: Pedar in-shoe pressure (99 sensors) during a 12-minute hallway walk (data/pedar/ folder present); balance recorded during sit-to-stand (Labview files); 24-h ECG; EMG listed with ME6000 monitoring; TCD, MRI.
   - Access: open access.
   - Licence as stated: "Creative Commons Attribution 4.0 International Public License"
   - Eligibility: meets the rule. Open.
3. INTRALIMB COORDINATION PATTERNS IN ABSENT, MILD AND SEVERE STAGES OF DIABETIC NEUROPATHY: LOOKING BEYOND KINEMATIC ANALYSIS OF GAIT CYCLE (figshare)
   - URL/DOI: https://figshare.com/articles/dataset/continuous_relative_phase_data/1574147 , 10.6084/m9.figshare.1574147.v5; published 16 October 2015; author Isabel Sacco (University of Sao Paulo).
   - Population and n: groups GCO (control), GDI (diabetes without neuropathy), GDN mild, GDN severe. The linked paper (Yi et al., PLoS One 2016, 10.1371/journal.pone.0147300) reports 47 diabetic patients (18 without neuropathy, 7 mild, 22 moderate-severe) and 13 controls.
   - Signals: lower-limb kinematics, joint angle phases and continuous relative phase during gait (one .rar, 2.0 MB).
   - Access: open download.
   - Licence as stated: none (the figshare record's licence field is empty).
   - Eligibility: meets the rule (motion-capture-derived kinematics, diabetic neuropathy population). Open; licence unstated. Record read through the figshare API; the HTML page returned 403.
4. In-shoe plantar temperature, normal and shear stress relationships during gait and rest periods for people living with and without diabetes (Mendeley Data)
   - URL/DOI: https://data.mendeley.com/datasets/nxfswyw7zz/1 , 10.17632/nxfswyw7zz.1; published 11 March 2026; University of Manchester (A. Haron); NCT05865353.
   - Population and n: n not stated on the record; the linked supplementary record (Loughborough, 10.17028/rd.lboro.29224406.v1, article Sci Rep 2025) states ten participants with diabetes and no ulcer history and ten healthy participants.
   - Signals: insole sensing of plantar normal stress, shear stress and temperature at hallux, first metatarsal head and calcaneus during 15 min treadmill walking and 20 min rest.
   - Access: open download ("Data Repository" folder).
   - Licence as stated: "CC BY 4.0"
   - Eligibility: meets the rule (pressure/shear sensors, diabetes population). Open.
5. Dynamic changes in compressive and shear plantar tissue properties during gait and rest in people living with and without diabetes (Mendeley Data)
   - URL/DOI: https://data.mendeley.com/datasets/9xjbd9xnph/3 , 10.17632/9xjbd9xnph.3; v3 published 7 August 2026 (Manchester group, same programme).
   - Population and n: people with and without diabetes; n not stated on the record.
   - Signals: calibrated compressive and shear plantar measurements during gait and rest (folders Code and Data; two readmes).
   - Access: open download.
   - Licence as stated: "CC BY 4.0"
   - Eligibility: meets the rule provisionally (in-shoe mechanical sensing during gait); confirm n and sensor content from the readme before cataloguing.
6. ECG, IMUs, and Foot Plantar Pressure Signals for Gait and Health Monitoring (IEEE DataPort)
   - URL/DOI: https://ieee-dataport.org/documents/ecg-imus-and-foot-plantar-pressure-signals-gait-and-health-monitoring , 10.21227/f4jr-k711; created 14 March 2025, updated 27 February 2026; Talha, Kyrarini, Buriro.
   - Population and n: individuals with and without diabetic peripheral neuropathy and cardiac autonomic neuropathy; n not stated on the page.
   - Signals: thigh and shank IMUs during controlled walking, in-shoe plantar pressure (ZNX-01), ECG/HRV (BioSignalsPlux). Only feature-level data are shared (Dataset_and_approval_letter.zip, 217 KB); raw signals by request to the author.
   - Access: "This dataset requires an IEEE DataPort Subscription to access."
   - Licence as stated: "Creative Commons Attribution" (linked to CC BY 4.0)
   - Eligibility: meets the rule with caveat (features only). Barrier.

### Borderline, recorded but not recommended
- Measurement of plantar pressure differences in the contralateral limb when using offloading modalities for diabetic foot ulcerations (Adelaide figshare, 10.25954/e6yc-n159, published 23 December 2025, "CC BY 4.0"): 22 outpatients with unilateral diabetic foot ulcer (from the linked J Foot Ankle Res 2025 paper), in-shoe pressure; the single file "Data Sheets.xlsx" (26 KB) holds peak plantar pressure and pressure-time integral values only. Eligible only if the catalogue accepts per-region summary values from a pressure sensor.
- Association between glycated hemoglobin and balance and plantar pressure distribution in patients with diabetic peripheral neuropathy (Mendeley, 10.17632/r8z85bnjm6.1, 21 March 2022, "CC BY 4.0"): Harris-mat ink footprints scored with Podiascan, Berg Balance Scale, TUG; one 13 KB spreadsheet. Not a recorded signal; not eligible.

### Not eligible or not catalogued
- Cerebromicrovascular Disease in Elderly with Diabetes (PhysioNet cded, 10.13026/00bm-0x81, CC BY 4.0): Data folder holds ECG and Labview autonomic/TCD recordings only; no movement signal.
- SciELO figshare items "Gait stability in diabetic peripheral neuropathy" (10.6084/m9.figshare.20017497), "INFLUENCE OF DIABETIC NEUROPATHY ON GAIT COMPLEXITY" (10.6084/m9.figshare.14285313), "Unsteady walking as a symptom in type 2 diabetes mellitus" (10.6084/m9.figshare.6044990): article figures and summary tables only.
- T&F figshare 10.6084/m9.figshare.25943511 (textured insoles RCT, 53 adults with DPN): supplementary documents only.
- In-Shoe Plantar Shear Stress Sensor Design, Calibration and Evaluation for the Diabetic Foot (Mendeley 10.17632/pcggh2rzm3.1): sensor design/calibration; human population not stated.
- PMC12215299 (86 T2DM with DPN, Win-Track): "not publicly available ... but are available from the corresponding author upon reasonable request."
- DFN-DS: not released (see above). mPRIME (Zenodo 10.5281/zenodo.11235373, CGM plus accelerometer, CC BY 4.0) is an insulin-resistance cohort that excludes antidiabetic treatment; not a diabetes population.

### Verdict E3
Eligible datasets exist: PhysioNet Cerebral Vasoregulation in Diabetes; PhysioNet Cerebral perfusion and cognitive decline in type 2 diabetes; figshare Sacco diabetic neuropathy gait kinematics (10.6084/m9.figshare.1574147); Mendeley nxfswyw7zz and 9xjbd9xnph (Manchester in-shoe stress); IEEE DataPort f4jr-k711 (barrier, features only). The August-September 2026 absence for "diabetic neuropathy gait" no longer holds: the Sacco figshare record (2015) and the two Novak PhysioNet databases (2020, 2021/2022) predate that search and were missed then. DFN-DS remains unreleased.

---

## E5 Dermatological (first search of this cell)

### Queries and repositories
- Web: "atopic dermatitis nocturnal scratching accelerometry dataset public"; "scratch detection wrist accelerometer dataset released open atopic dermatitis video annotated publicly available" (extended); "pruritus chronic itch nocturnal scratch actigraphy dataset physionet OR zenodo OR synapse OR dryad"; "psoriatic arthritis gait OR hand function dataset open motion capture inertial"; "systemic sclerosis hand function dataset accelerometer OR motion capture OR range of motion open data"; "burn scar contracture range of motion motion capture dataset open OR epidermolysis bullosa hand function sensor dataset"; "Webster Psorcast ... data availability Synapse".
- Zenodo API (datasets, incl. Dryad): `(scratch OR scratching OR itch OR pruritus) AND (accelerometer OR actigraphy OR wearable OR wrist)` (6 hits, animal/unrelated); `"atopic dermatitis" AND (actigraphy OR accelerometer OR sleep OR movement)` (6 hits, none with recordings); `(psoriasis OR "psoriatic arthritis") AND (gait OR sensor OR accelerometer OR kinematics OR smartphone)` (0); `(scleroderma OR "systemic sclerosis") AND (hand OR motion OR range OR kinematics OR sensor)` (0); `"epidermolysis bullosa" AND (hand OR gait OR motion OR function)` (0); `(burn OR "burn scar" OR contracture) AND ("range of motion" OR kinematics OR "motion capture" OR gait)` (3, none relevant).
- figshare API: "psoriatic arthritis gait" (0), "systemic sclerosis hand" (30, none with movement), "scratching accelerometer" (2, animal), "atopic dermatitis actigraphy" (0), "epidermolysis bullosa" (30, case-report supplements), "burn scar range of motion" (0).
- Synapse (REST API), NYU Health Sciences Data Catalog, PhysioNet, Mendeley, IEEE DataPort, Kaggle, 4TU.ResearchData (burn contraction model data, not human motion).

### Eligible dataset
1. Psorcast In-Clinic Validation - Public Release (Synapse project syn26840742; catalogued in the NYU Data Catalog as dataset 10718)
   - URL: https://www.synapse.org/#!Synapse:syn26840742 ; NYU catalog https://datacatalog.med.nyu.edu/dataset/10718 . Synapse project created 17 January 2022, modified 23 August 2023. Paper: Webster et al., J Rheumatol 2024;51(8):781-789, 10.3899/jrheum.2024-0074.
   - Population and n: 104 adults; 79 psoriatic arthritis, 16 psoriasis, 9 healthy controls (counts from the paper's abstract); NYU Langone and Brigham and Women's Hospital, 2019-2021.
   - Signals: smartphone motion sensors during a 30-second walk (gait features) and a digital jar-open task (full-arm rotation); also photos, joint counts, surveys.
   - Access: NYU catalog says "Free to All", deidentified data "available on the Synapse platform"; the Synapse API reports zero access requirements on the project (Synapse downloads normally need a free account).
   - Licence as stated: none stated on the NYU catalog page or the Synapse project metadata ("Free to All" is the only access wording).
   - Eligibility: meets the rule (body-worn inertial sensing, PsA population). Catalogue as registration (free Synapse account) rather than application; licence unstated.

### Candidates examined, not catalogued
- COTIDIANA Dataset (Zenodo 10.5281/zenodo.13628911, 2 September 2024, "Creative Commons Attribution Non Commercial No Derivatives 4.0 International", open): 31 patients with rheumatic and musculoskeletal diseases and 28 controls; smartphone IMU walking, keystroke dynamics, TUG, Moberg pick-up. The record gives no diagnosis breakdown, so membership in E5 (PsA or systemic sclerosis) is unconfirmed; it belongs to a rheumatology cell unless the codebook shows PsA or SSc.
- Nocturnal scratch: Pfizer npj Digit Med 2021 (33 AD, GeneActiv 100 Hz): "Upon request, and subject to review, Pfizer will provide the data ..."; AbbVie Sensors 2024 (7 participants, Apple Watch): "Upon request and subject to review, AbbVie will provide the aggregated and raw data ..."; Moreau et al. IEEE JBHI 2017 (24 participants), MIT RF-scratch thesis (370 nights), trials NCT03490877, NCT03873220, NCT05583019, NCT04262791, NCT06448689: no dataset record found.
- Systemic sclerosis hand function, epidermolysis bullosa hand function, burn scar contracture motion (ACT dataset on written request to the American Burn Association; GONI cohort; Burn Model System database): no publicly listed movement dataset found.

### Verdict E5
Eligible datasets exist: Psorcast In-Clinic Validation (Synapse syn26840742, PsA/psoriasis smartphone gait and arm rotation). For nocturnal scratching (atopic dermatitis, pruritus), systemic sclerosis hand function, epidermolysis bullosa and burn scar contracture: no eligible dataset found on 14 December 2026.

---

## E7 Psychiatric

### Queries and repositories
- Web: "Depresjon dataset actigraphy depression Simula"; "HYPERAKTIV ADHD dataset activity heart rate Simula"; "PSYKOSE dataset schizophrenia motor activity zenodo"; "\"OBF-Psychiatric\" Scientific Data 2025 ..."; "catatonia dataset movement video accelerometry public"; "depression gait dataset Kinect skeleton public download psychomotor retardation"; "bipolar disorder actigraphy open dataset zenodo OR physionet OR figshare"; "ADHD children actigraphy accelerometer dataset open access data descriptor"; "schizophrenia motion capture OR body movement dataset open public video pose negative symptoms"; "antipsychotic exposed patients actigraphy dataset open OR tardive dyskinesia dataset accelerometer public"; "GLOBEM dataset ..."; "site:physionet.org actigraphy depression OR schizophrenia OR bipolar database"; "DAIC-WOZ ..."; "Androids corpus ..."; "MODMA ..."; "Scientific Data data descriptor 2026 actigraphy psychiatric patients dataset"; "synapse.org dataset depression OR schizophrenia OR bipolar wearable accelerometer actigraphy public"; "Multimodal Depression Dataset ... 254 participants"; "C-MIND ...".
- Zenodo API (datasets): `catatonia OR catatonic` (4); `(depression OR depressive) AND (actigraphy OR accelerometer OR gait OR "motor activity")` (13); `schizophrenia AND (...)` (6); `(bipolar OR mania) AND (...)` (4); `(ADHD OR hyperactivity) AND (...)` (3); `(antipsychotic OR neuroleptic OR "tardive dyskinesia") AND (...)` (3).
- figshare API: "catatonia" (30), "schizophrenia actigraphy" (2), "depression actigraphy" (30), "bipolar actigraphy" (3), "ADHD accelerometer" (1).
- OSF API (Psykose, HYPERAKTIV), PhysioNet (GLOBEM, Bridge2AI-Voice), USC ICT (DAIC-WOZ), GitHub (Androids), UK Data Service ReShare (MODMA), NYU Data Catalog (catatonia).

### Eligible datasets (record page read)
1. DEPRESJON dataset
   - URL/DOI: https://zenodo.org/record/1219550 , 10.5281/zenodo.1219550; v1 published 17 April 2018, modified 24 January 2020. Also at datasets.simula.no/depresjon (page not readable on 14 Dec 2026, TLS error).
   - Population and n: 23 unipolar and bipolar depressed patients, 32 healthy controls; MADRS ratings.
   - Signals: wrist actigraphy, activity counts per minute (Actiwatch AW4, right wrist, 32 Hz, per PMC6468429).
   - Access: open download (depresjon-dataset.zip, 4.3 MB).
   - Licence as stated: "Creative Commons Attribution Non Commercial 4.0 International"
   - Eligibility: meets the rule. Open.
2. PSYKOSE - Motor Activity Database of Patients with Schizophrenia
   - URL: https://osf.io/dgjzu (also datasets.simula.no/psykose). OSF API: public = true.
   - Population and n: 22 patients with schizophrenia, 32 healthy controls (Haukeland University Hospital); per search snippets of the Simula page.
   - Signals: wrist actigraphy (motor activity) over several days; demographics and expert ratings.
   - Access: open download.
   - Licence as stated (OSF): "CC-By Attribution 4.0 International". Simula terms (from search snippet, page not readable): research and educational use open, competitions and commercial use need prior written permission.
   - Eligibility: meets the rule. Open. Patients are antipsychotic-treated inpatients/outpatients, so this also partly serves the "antipsychotic-exposed actigraphy" target.
3. HYPERAKTIV: An Activity Dataset from Patients with Attention-Deficit/Hyperactivity Disorder (ADHD)
   - URL: https://osf.io/3agwr (also datasets.simula.no/hyperaktiv, github.com/simula/hyperaktiv). OSF API: public = true.
   - Population and n: 51 adult ADHD patients, 52 clinical controls (MMSys 2021).
   - Signals: wrist activity (actigraphy) and chest-worn ECG heart rate; CPT-II neuropsychological test; demographics and mental-state scores.
   - Access: open download.
   - Licence as stated (OSF): "CC-By Attribution 4.0 International". Simula terms as above (from search snippet).
   - Eligibility: meets the rule. Open.
4. OBF-Psychiatric, a motor activity dataset of patients diagnosed with major depression, schizophrenia, and ADHD
   - URL/DOI: https://zenodo.org/records/13754984 , 10.5281/zenodo.13754984; v2 published 12 September 2024 (the /latest link resolves to v2). Data descriptor: Sci Data 12, 32 (2025), 10.1038/s41597-025-04384-3.
   - Population and n: 162 individuals, 1,565 days of motor activity; bipolar and unipolar depression, schizophrenia, ADHD, a clinical control group and healthy controls. Aggregates and homogenises DEPRESJON, PSYKOSE and HYPERAKTIV (per the descriptor abstract).
   - Signals: wrist actigraphy (motor activity).
   - Access: open download (OBF-Psychiatric Dataset.zip, 10.4 MB).
   - Licence as stated: "Creative Commons Attribution 4.0 International"
   - Eligibility: meets the rule. Open. Catalogue as an aggregate that supersedes the three source records, or list all four with an "aggregated in" link to avoid double counting subjects.
5. HRV-ACC: a dataset with R-R intervals and accelerometer data for the diagnosis of psychotic disorders using a Polar H10 wearable sensor
   - URL/DOI: https://zenodo.org/records/21886112 , 10.5281/zenodo.21886112; v2 published 21 July 2023 (record metadata modified 11 August 2026). Paper: Comput Biol Med 176:108544.
   - Population and n: 30 psychiatric-ward patients with schizophrenia or bipolar disorder, 30 healthy controls; PANSS scores.
   - Signals: Polar H10 chest strap three-axis accelerometer (milli-g) and R-R intervals, 70 min to about 2 h per person.
   - Access: open download (290.7 MB in total).
   - Licence as stated: "Creative Commons Attribution 4.0 International"
   - Eligibility: meets the rule. Open. Inpatients, so antipsychotic exposure is likely (not stated on the record).
6. DIAPASON Project (two Zenodo records)
   - a) "DIAPASON Project - Patterns of antipsychotic prescription and accelerometer-based physical activity levels in people with schizophrenia spectrum disorders: a multicenter, prospective study", https://zenodo.org/records/6651539 , 10.5281/zenodo.6651539, published 16 June 2022.
   - b) "DIAPASON Project- Datasets of the three AIMS", https://zenodo.org/records/8186103 , 10.5281/zenodo.8186103, published 26 July 2023.
   - Population and n: schizophrenia spectrum disorder in residential and outpatient settings plus matched healthy controls (records give no n; the Int Clin Psychopharmacol paper reports 620 patients and 114 controls across 37 Italian centres, of whom a subgroup wore the accelerometer).
   - Signals: wrist-worn accelerometer for physical activity and sleep-wake rhythm over 7 days; antipsychotic prescription data; experience sampling.
   - Access: files restricted; "Any scientist can obtain access to the study dataset writing to the Principal Investigator" with an outline of analyses.
   - Licence as stated: none stated on either record.
   - Eligibility: meets the rule. Barrier. This is the clearest antipsychotic-exposed actigraphy dataset found.
7. Multimodal Depression Dataset (Zenodo)
   - URL/DOI: https://zenodo.org/records/14052750 , 10.5281/zenodo.14052750; v0.1 published 7 November 2024; UCAS and Institute of Psychology, CAS.
   - Population and n: 254 participants; clinical status not described on the record.
   - Signals: video, audio, EEG and gait (sensor not named).
   - Access: restricted; Google-form request, reviewed case by case.
   - Licence as stated: "Creative Commons Attribution 4.0 International"
   - Eligibility: provisional. Signals qualify; population membership (diagnosed depression vs screening scores) must be confirmed before cataloguing. Barrier.
8. DAIC-WOZ Database and Extended DAIC (USC ICT)
   - URL: https://dcapswoz.ict.usc.edu/
   - Population and n: DAIC-WOZ 189 interview sessions (7-33 min) for distress conditions including depression and PTSD; Extended DAIC n not stated.
   - Signals: participant audio (voice), video-derived facial and head-pose features (OpenFace, per the AVEC 2017 documentation; raw video not released), transcripts.
   - Access: application form signed and submitted from an academic e-mail; "only allowed to distribute the data to academics and other non-profit researchers."
   - Licence as stated: no licence name on the page; EULA (non-commercial research, no redistribution) per its documentation.
   - Eligibility: meets the rule through voice and video-derived head pose, population is screened for depression rather than uniformly diagnosed. Barrier.
9. Androids Depression Corpus
   - URL: https://github.com/androidscorpus/data
   - Population and n: Italian speakers; reading task 112 files (54 controls, 58 patients), interview task 116 speakers (52 controls, 64 patients diagnosed with depression).
   - Signals: voice (WAV, read and interview speech).
   - Access: download link (Dropbox, 3.69 GB) under conditions accepted by downloading.
   - Licence as stated: no licence; terms: "The data must be used for academic research (non-commercial) purposes only;" "The Corpus must not be further distributed;".
   - Eligibility: meets the rule through voice. Terms-gated download (catalogue as open with terms, or barrier per catalogue convention).
10. MODMA, Multi-modal Open Dataset for Mental-disorder Analysis, Experimental Data 2014-2016 (UK Data Service ReShare)
    - URL/DOI: https://reshare.ukdataservice.ac.uk/854301 , 10.5255/UKDA-SN-854301; published 9 February 2022; Lanzhou University. Also distributed at modma.lzu.edu.cn (page not readable, HTTP 412).
    - Population and n: audio set 23 MDD outpatients and 29 controls; EEG sets 53 and 55 participants.
    - Signals: voice (interview, reading, picture description); resting and task EEG (not counted as motor).
    - Access: EEG open; the audio archive is restricted to registered users ("UK Data Service End User Licence").
    - Licence as stated: EEG files "Creative Commons: Attribution 4.0 International (CC BY 4.0)"; audio "UK Data Service End User Licence".
    - Eligibility: meets the rule through the audio component only. Barrier (registration).
11. Bridge2AI-Voice: An ethically-sourced, diverse voice dataset linked to health information (PhysioNet)
    - URL/DOI: https://physionet.org/content/b2ai-voice/ , v4.0.0 DOI 10.13026/hh2a-kn84 (latest-version DOI 10.13026/37yb-1t42); v4.0.0 published 19 October 2026.
    - Population and n: 1,370 participants, 48,226 recordings; cohorts include mood/psychiatric disorders (depression, bipolar disorder, anxiety) among neurological, voice and respiratory cohorts.
    - Signals: derived voice features (spectrograms, MFCC, pitch, articulatory traces); "This PhysioNet project does not contain raw audios" (raw audio via Synapse after institutional sign-off).
    - Access: credentialed PhysioNet access plus data use agreement.
    - Licence as stated: "Bridge2AI Voice Registered Access License"
    - Eligibility: meets the rule through voice for its psychiatric cohort. Barrier. Check whether the catalogue already lists it under another cell.

### Candidates examined, not eligible or not catalogued
- Catatonia: Zenodo 10.5281/zenodo.15801759 (redirect target of 12131718, linked from NYU catalog 10702) and 10.5281/zenodo.20617373 ("Development of a rating instrument to identify catatonia by virtual viewing of motor assessments", CC BY 4.0) contain rating scales, checklists and spreadsheets only; the videos rated are not deposited. Zenodo 10.5281/zenodo.6242591 (paediatric psychiatric autoimmune conditions, catatonia) is restricted clinical data without a movement signal. Catatonia actigraphy (von Kanel et al., Front Psychiatry 2022, 86 inpatients): no data deposit found.
- Movement and Mental health in Children (Zenodo 10.5281/zenodo.14875672, 15 Dec 2024, "Creative Commons Attribution 4.0 International", open): Apple Watch Series 7 accelerometer (100 Hz) in primary-school children with SDQ and SNAP-IV scores; no diagnosis on the record; community sample, so not E7 (possible "ADHD symptoms" note only).
- GLOBEM (PhysioNet, v1.1, "PhysioNet Credentialed Health Data License 1.5.0"): Fitbit steps and sleep features in undergraduate students with depression screening labels; not a clinical population.
- Bipolar actigraphy, 115 patients (Zenodo 10.5281/zenodo.15879387): preprint PDFs only, no data files.
- figshare 10.6084/m9.figshare.30542843 (single-case bipolar actigraphy, no licence) is n = 1 summary data; figshare 10.6084/m9.figshare.29144716 (schizophrenia vs schizotypy actigraphy supplement) reuses PSYKOSE patients.
- Kinect depression gait studies (Shandong 85+85; 126+121; 95 students; 1,200-subject video gait): no public record found. Schizophrenia motion capture and motion-energy studies (Heidelberg, Bern): no public record found. CALYPSO (arXiv 2504.13331), DeeP-DD (arXiv 2507.22088, n = 8), C-MIND (AAAI 2026): no data record or statement.
- Zenodo 10.5281/zenodo.15866962 (adult ADHD classification from accelerometry, restricted) is a derivative analysis of OBF-Psychiatric/HYPERAKTIV, not a new dataset.
- Resting EEG-only psychiatric datasets (e.g. MODMA EEG, Kaggle/IEEE DataPort ADHD EEG) are outside the rule unless a motor task is recorded.

### Verdict E7
Eligible datasets exist: DEPRESJON, PSYKOSE, HYPERAKTIV, OBF-Psychiatric (aggregate of the three), HRV-ACC, DIAPASON (barrier), DAIC-WOZ (barrier, voice and head pose), Androids Corpus (voice, terms-gated), MODMA audio (barrier), Bridge2AI-Voice psychiatric cohorts (barrier), and provisionally the Multimodal Depression Dataset (barrier, population to confirm). For catatonia: no eligible dataset found on 14 December 2026 (the earlier absence stands; the two Zenodo catatonia records hold rating sheets only).

---

## Summary table

| Cell | Verdict on 14 December 2026 | Eligible records |
|---|---|---|
| E1 endocrine | No eligible dataset found | none |
| E2 metabolic | Eligible dataset exists (Wilson disease still absent) | GLUT1-DS inertial gait, Zenodo 13885693 (barrier) |
| E3 diabetes | Eligible datasets exist | PhysioNet cerebral-vasoreg-diabetes (open); PhysioNet cerebral-perfusion-diabetes (open); figshare 1574147 Sacco DN kinematics (open, no licence); Mendeley nxfswyw7zz (open); Mendeley 9xjbd9xnph (open, provisional); IEEE DataPort f4jr-k711 (barrier, features). DFN-DS not released |
| E5 dermatological | Eligible dataset exists (scratch, SSc, EB, burn absent) | Psorcast In-Clinic Validation, Synapse syn26840742 (free account, licence unstated) |
| E7 psychiatric | Eligible datasets exist (catatonia absent) | DEPRESJON, PSYKOSE, HYPERAKTIV, OBF-Psychiatric, HRV-ACC (open); DIAPASON, DAIC-WOZ, MODMA audio, Bridge2AI-Voice (barrier); Androids (terms); Multimodal Depression Dataset (barrier, provisional) |

---

## Catalogued on 14 December 2026

At the owner's decision the eligible datasets entered the registry the same day, before the freeze of 14 December
2026 (docs/datasets_index.csv, docs/license_matrix.csv, one datacard each):

| Registry id | Cell | Access case | Record |
|---|---|---|---|
| glut1ds_gait | E2 | barrier (request) | 10.5281/zenodo.13885693 |
| cerebral_vasoreg_diabetes | E3 | recipe | 10.13026/m40k-4758 |
| cerebral_perfusion_diabetes | E3 | recipe | 10.13026/whjz-e968 |
| sacco_dn_gait_kinematics | E3, D4 | recipe (no licence stated) | 10.6084/m9.figshare.1574147.v5 |
| manchester_plantar_stress | E3 | recipe | 10.17632/nxfswyw7zz.1 |
| ieee_dpn_gait_ecg | E3, D4 | barrier (subscription, features only) | 10.21227/f4jr-k711 |
| psorcast_inclinic | E5, E4 context | recipe (free Synapse account, no licence stated) | Synapse syn26840742 |
| hrv_acc_psychosis | E7 | recipe | 10.5281/zenodo.21886112 |
| diapason_ssd_actigraphy | E7, E6 context | barrier (application) | 10.5281/zenodo.6651539, 10.5281/zenodo.8186103 |
| androids_depression_corpus | E7 | recipe (terms forbid redistribution) | github.com/androidscorpus/data |
| modma_audio | E7 | recipe (UK Data Service registration) | 10.5255/UKDA-SN-854301 |
| bridge2ai_voice | E7 (other cohorts not yet indexed) | barrier (credentialed access, DUA) | 10.13026/hh2a-kn84 |

obf_psychiatric (already catalogued, Zenodo 13754984) gains E7: OBF-Psychiatric aggregates DEPRESJON, PSYKOSE and
HYPERAKTIV, which are therefore not catalogued separately. Not catalogued: Mendeley 9xjbd9xnph (a second deposit of
the Manchester study; the record states neither n nor sensor content), the Multimodal Depression Dataset (Zenodo
14052750; the record describes 254 participants without a diagnosis), DAIC-WOZ (labelled by a depression
questionnaire rather than a diagnosis, the rule applied to GLOBEM). None of the new datasets is fetched or
harmonized.

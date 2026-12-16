# PADS: Parkinson's Disease Smartwatch dataset (PhysioNet)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "PADS: Parkinson's Disease Smartwatch dataset (PhysioNet)",
 "description": "PADS: Parkinson's Disease Smartwatch dataset (PhysioNet). MoveAtlas imu family. 469 subjects. licence CC BY-NC-SA 4.0.",
 "identifier": "https://physionet.org/content/parkinsons-disease-smartwatch/1.0.0/",
 "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "A1 Tremor",
  "B2 Bradykinesia",
  "D3 Pyramidal syndromes",
  "M2 Inertial (IMU)"
 ],
 "url": "https://physionet.org/content/parkinsons-disease-smartwatch/1.0.0/",
 "isAccessibleForFree": true,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-harmonized">harmonized</span>&nbsp; <span class="ma-badge ma-hosted">hosted</span>&nbsp; <code>pads</code>

<span class="ma-tag">Tremor</span><span class="ma-tag">Bradykinesia</span><span class="ma-tag">Pyramidal syndromes</span><span class="ma-tag">Inertial (IMU)</span>

| | |
|---|---|
| **Taxonomy cells** | A1, B2, D3 (differential cohorts: ET, atypical parkinsonism, MS; D3 is the nearest cell for the MS arm, adjudication of 1 September 2026); M2 |
| **Subjects** | 469 |
| **Status** | harmonized (2026-08-25) |
| **License** | CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0, stated on the PhysioNet page, read 2026-09-16) |
| **MoveAtlas record** | [10.5281/zenodo.22310664](https://doi.org/10.5281/zenodo.22310664) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("pads")
records, meta = ds.get_data()
```

## License and access

- **License**: CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0, stated on the PhysioNet page, read 2026-09-16)
- **Redistribution**: yes (non-commercial, share-alike: the copy carries CC BY-NC-SA 4.0)
- **Access route**: downloaded (12,689 files, SHA256-verified mirror)
- **Source**: <https://physionet.org/content/parkinsons-disease-smartwatch/1.0.0/>

## Publications

- Varghese, Julian; Brenner, Alexander; Fujarski, Michael; van Alen, Catharina Marie; Plagwitz, Lucas; Warnecke, Tobias (2024). *Machine Learning in the Parkinson’s disease smartwatch (PADS) dataset*. npj Parkinson's Disease. DOI: [10.1038/s41531-023-00625-7](https://doi.org/10.1038/s41531-023-00625-7)

```bibtex
@article{pads_paper_2024,
  title = {Machine Learning in the Parkinson’s disease smartwatch (PADS) dataset},
  author = {Varghese, Julian and Brenner, Alexander and Fujarski, Michael and van Alen, Catharina Marie and Plagwitz, Lucas and Warnecke, Tobias},
  year = {2024},
  doi = {10.1038/s41531-023-00625-7},
  journal = {npj Parkinson's Disease}
}
```

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: pads
- **family**: imu
- **MoveAtlas cells**: A1, B2, D3 (differential cohorts: ET, atypical parkinsonism, MS; D3 is the nearest cell for the MS arm, adjudication of 1 September 2026); M2
- **population**: 469 subjects: 276 PD, 79 healthy, 60 other movement disorders, 28 essential tremor, 15 atypical parkinsonism, 11 MS; NMS questionnaires
- **n_subjects**: 469
- **signal**: 2 Apple Watch (both wrists), 100 Hz, 11-task battery (Relaxed, StretchHold, LiftHold, HoldWeight, PointFinger, DrinkGlas, CrossArms, TouchIndex, TouchNose, Entrainment...), ~20.5 s each; channels+units self-described per observation (acc g, gyro rad/s)
- **license**: CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0, stated on the PhysioNet page, read 2026-09-16); redistribution: yes (non-commercial, share-alike: the copy carries CC BY-NC-SA 4.0)
- **access**: downloaded (12,689 files, SHA256-verified mirror)
- **link**: https://physionet.org/content/pads/
- **ingestion**: ingest_pads.py -> canonical_imu.pkl (one record per wrist, no cross-device resampling) + pads_subject_table.csv + audit. MEASURED CAVEAT: CoreMotion userAcceleration = gravity REMOVED at source (median \|acc\| ~0.004 g at rest); flagged as acc_content=linear_no_gravity

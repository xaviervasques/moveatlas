# HRV-ACC: R-R intervals and accelerometer data in psychotic disorders, Polar H10 (Zenodo 21886112)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "HRV-ACC: R-R intervals and accelerometer data in psychotic disorders, Polar H10 (Zenodo 21886112)",
 "description": "HRV-ACC: R-R intervals and accelerometer data in psychotic disorders, Polar H10 (Zenodo 21886112). MoveAtlas imu family. 60 (30 patients, 30 healthy) subjects. licence CC BY 4.0.",
 "identifier": "https://doi.org/10.5281/zenodo.21886112",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "E7 Psychiatric",
  "C1 Normal adult movement",
  "M2 Inertial (IMU)"
 ],
 "url": "https://doi.org/10.5281/zenodo.21886112",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-recipe">recipe</span>&nbsp; <code>hrv_acc_psychosis</code>

<span class="ma-tag">Psychiatric</span><span class="ma-tag">Normal adult movement</span><span class="ma-tag">Inertial (IMU)</span>

| | |
|---|---|
| **Taxonomy cells** | E7 (schizophrenia or bipolar disorder, psychiatric ward inpatients, 30); C1 (healthy, 30); M2 |
| **Subjects** | 60 (30 patients, 30 healthy) |
| **Ages** | adults |
| **Status** | catalogued (2026-12-14) |
| **License** | CC BY 4.0 (Zenodo 21886112, read 2026-12-14; re-verify at fetch) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("hrv_acc_psychosis")
ds.info   # recipe: get_data() explains the route
```

## License and access

- **License**: CC BY 4.0 (Zenodo 21886112, read 2026-12-14; re-verify at fetch)
- **Redistribution**: unknown
- **Access route**: direct download (zenodo 21886112)
- **Source**: <https://doi.org/10.5281/zenodo.21886112>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: hrv_acc_psychosis
- **family**: imu
- **MoveAtlas cells**: E7 (schizophrenia or bipolar disorder, psychiatric ward inpatients, 30); C1 (healthy, 30); M2
- **n_subjects**: 60 (30 patients, 30 healthy)
- **signal**: Polar H10 chest accelerometer and R-R intervals, 1.5 to 2 h per person
- **license**: CC BY 4.0 (Zenodo 21886112, read 2026-12-14; re-verify at fetch); redistribution: unknown
- **access**: direct download (zenodo 21886112)
- **link**: https://doi.org/10.5281/zenodo.21886112

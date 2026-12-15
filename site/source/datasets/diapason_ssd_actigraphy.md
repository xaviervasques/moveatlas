# DIAPASON: wrist actigraphy in schizophrenia spectrum disorders (Zenodo 6651539 and 8186103)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "DIAPASON: wrist actigraphy in schizophrenia spectrum disorders (Zenodo 6651539 and 8186103)",
 "description": "DIAPASON: wrist actigraphy in schizophrenia spectrum disorders (Zenodo 6651539 and 8186103). MoveAtlas imu family. licence none stated on either Zenodo record.",
 "identifier": "https://doi.org/10.5281/zenodo.8186103",
 "license": "none stated on either Zenodo record (read 2026-12-14); files restricted",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "E7 Psychiatric",
  "E6 Iatrogenic",
  "C1 Normal adult movement",
  "M2 Inertial (IMU)"
 ],
 "url": "https://doi.org/10.5281/zenodo.8186103",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-barrier">barrier</span>&nbsp; <code>diapason_ssd_actigraphy</code>

<span class="ma-tag">Psychiatric</span><span class="ma-tag">Iatrogenic</span><span class="ma-tag">Normal adult movement</span><span class="ma-tag">Inertial (IMU)</span>

| | |
|---|---|
| **Taxonomy cells** | E7 (schizophrenia spectrum disorders, residential and outpatient); E6 context (antipsychotic exposure recorded); C1 (matched healthy controls); M2 |
| **Subjects** | not stated on the records (accelerometer subgroup of a 37-centre study) |
| **Ages** | adults |
| **Status** | documented access barrier (2026-12-14) |
| **License** | none stated on either Zenodo record (read 2026-12-14); files restricted |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("diapason_ssd_actigraphy")
ds.info   # barrier: get_data() explains the route
```

## License and access

- **License**: none stated on either Zenodo record (read 2026-12-14); files restricted
- **Redistribution**: no
- **Access route**: application to the principal investigator with an outline of the analyses (Zenodo 6651539, 8186103)
- **Source**: <https://doi.org/10.5281/zenodo.8186103>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: diapason_ssd_actigraphy
- **family**: imu
- **MoveAtlas cells**: E7 (schizophrenia spectrum disorders, residential and outpatient); E6 context (antipsychotic exposure recorded); C1 (matched healthy controls); M2
- **n_subjects**: not stated on the records (accelerometer subgroup of a 37-centre study)
- **signal**: wrist accelerometer over 7 days (activity and sleep-wake rhythm)
- **license**: none stated on either Zenodo record (read 2026-12-14); files restricted; redistribution: no
- **access**: application to the principal investigator with an outline of the analyses (Zenodo 6651539, 8186103)
- **link**: https://doi.org/10.5281/zenodo.8186103

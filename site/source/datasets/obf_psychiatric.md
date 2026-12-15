# OBF-Psychiatric motor-activity actigraphy (incl. antipsychotic-treated schizophrenia)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "OBF-Psychiatric motor-activity actigraphy (incl. antipsychotic-treated schizophrenia)",
 "description": "OBF-Psychiatric motor-activity actigraphy (incl. antipsychotic-treated schizophrenia). MoveAtlas imu family. 162 subjects. licence CC BY 4.0.",
 "identifier": "https://zenodo.org/records/13754984",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "E7 Psychiatric",
  "E6 Iatrogenic",
  "M2 Inertial (IMU)"
 ],
 "url": "https://zenodo.org/records/13754984",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-recipe">recipe</span>&nbsp; <code>obf_psychiatric</code>

<span class="ma-tag">Psychiatric</span><span class="ma-tag">Iatrogenic</span><span class="ma-tag">Inertial (IMU)</span>

| | |
|---|---|
| **Taxonomy cells** | E7 (major depression, bipolar disorder, schizophrenia, ADHD); E6 drug-exposed context; M2 |
| **Subjects** | 162 |
| **Status** | acquired (2026-09-05) |
| **License** | CC BY 4.0 (Zenodo 13754984, re-verify at fetch) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("obf_psychiatric")
ds.info   # recipe: get_data() explains the route
```

## License and access

- **License**: CC BY 4.0 (Zenodo 13754984, re-verify at fetch)
- **Redistribution**: unknown
- **Access route**: zenodo 13754984
- **Source**: <https://zenodo.org/records/13754984>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **MoveAtlas cells**: E7 (major depression, bipolar disorder, schizophrenia, ADHD); E6 drug-exposed context; M2

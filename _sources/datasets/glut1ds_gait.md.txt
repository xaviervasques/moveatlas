# Clinical and instrumental gait phenotyping in GLUT1 deficiency syndrome (Zenodo 13885693)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "Clinical and instrumental gait phenotyping in GLUT1 deficiency syndrome (Zenodo 13885693)",
 "description": "Clinical and instrumental gait phenotyping in GLUT1 deficiency syndrome (Zenodo 13885693). MoveAtlas imu family. 64 (32 GLUT1DS, 32 matched healthy controls per the related trial NCT05887739) subjects. licence CC BY 4.0.",
 "identifier": "https://doi.org/10.5281/zenodo.13885693",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "E2 Metabolic",
  "C1 Normal adult movement",
  "M2 Inertial (IMU)"
 ],
 "url": "https://doi.org/10.5281/zenodo.13885693",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-barrier">barrier</span>&nbsp; <code>glut1ds_gait</code>

<span class="ma-tag">Metabolic</span><span class="ma-tag">Normal adult movement</span><span class="ma-tag">Inertial (IMU)</span>

| | |
|---|---|
| **Taxonomy cells** | E2 (GLUT1 deficiency syndrome, an inborn error of brain glucose transport); C1 (healthy controls); M2 |
| **Subjects** | 64 (32 GLUT1DS, 32 matched healthy controls per the related trial NCT05887739) |
| **Status** | documented access barrier (2026-12-14) |
| **License** | CC BY 4.0 (Zenodo record metadata, read 2026-12-14); files restricted |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("glut1ds_gait")
ds.info   # barrier: get_data() explains the route
```

## License and access

- **License**: CC BY 4.0 (Zenodo record metadata, read 2026-12-14); files restricted
- **Redistribution**: no
- **Access route**: access request through Zenodo (files restricted, no file list visible)
- **Source**: <https://doi.org/10.5281/zenodo.13885693>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: glut1ds_gait
- **family**: imu
- **MoveAtlas cells**: E2 (GLUT1 deficiency syndrome, an inborn error of brain glucose transport); C1 (healthy controls); M2
- **n_subjects**: 64 (32 GLUT1DS, 32 matched healthy controls per the related trial NCT05887739)
- **signal**: one inertial sensor at L5 during walking; trunk-acceleration gait indices
- **license**: CC BY 4.0 (Zenodo record metadata, read 2026-12-14); files restricted; redistribution: no
- **access**: access request through Zenodo (files restricted, no file list visible)
- **link**: https://doi.org/10.5281/zenodo.13885693

# Cerebral perfusion and cognitive decline in type 2 diabetes (PhysioNet)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "Cerebral perfusion and cognitive decline in type 2 diabetes (PhysioNet)",
 "description": "Cerebral perfusion and cognitive decline in type 2 diabetes (PhysioNet). MoveAtlas imu family. 140 (70 type 2 diabetes, 70 controls) subjects. licence CC BY 4.0.",
 "identifier": "https://doi.org/10.13026/whjz-e968",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "E3 Diabetes-related",
  "C3 Aging",
  "M3 Plantar force"
 ],
 "url": "https://doi.org/10.13026/whjz-e968",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-recipe">recipe</span>&nbsp; <code>cerebral_perfusion_diabetes</code>

<span class="ma-tag">Diabetes-related</span><span class="ma-tag">Aging</span><span class="ma-tag">Plantar force</span>

| | |
|---|---|
| **Taxonomy cells** | E3 (type 2 diabetes, 70); C3 (controls aged 50-85, 70); M3 |
| **Subjects** | 140 (70 type 2 diabetes, 70 controls) |
| **Ages** | 50-85 y |
| **Status** | catalogued (2026-12-14) |
| **License** | CC BY 4.0 (PhysioNet page, read 2026-12-14; re-verify at fetch) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("cerebral_perfusion_diabetes")
ds.info   # recipe: get_data() explains the route
```

## License and access

- **License**: CC BY 4.0 (PhysioNet page, read 2026-12-14; re-verify at fetch)
- **Redistribution**: unknown
- **Access route**: direct download (PhysioNet open access)
- **Source**: <https://doi.org/10.13026/whjz-e968>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: cerebral_perfusion_diabetes
- **family**: imu
- **MoveAtlas cells**: E3 (type 2 diabetes, 70); C3 (controls aged 50-85, 70); M3
- **n_subjects**: 140 (70 type 2 diabetes, 70 controls)
- **signal**: Pedar in-shoe plantar pressure during a 12-minute walk; balance during sit-to-stand
- **license**: CC BY 4.0 (PhysioNet page, read 2026-12-14; re-verify at fetch); redistribution: unknown
- **access**: direct download (PhysioNet open access)
- **link**: https://doi.org/10.13026/whjz-e968

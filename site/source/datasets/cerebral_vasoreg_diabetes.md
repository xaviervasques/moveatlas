# Cerebral Vasoregulation in Diabetes (PhysioNet)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "Cerebral Vasoregulation in Diabetes (PhysioNet)",
 "description": "Cerebral Vasoregulation in Diabetes (PhysioNet). MoveAtlas imu family. 86 (37 type 2 diabetes, 49 controls; Pedar data for 26) subjects. licence CC BY 4.0.",
 "identifier": "https://doi.org/10.13026/m40k-4758",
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
 "url": "https://doi.org/10.13026/m40k-4758",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-recipe">recipe</span>&nbsp; <code>cerebral_vasoreg_diabetes</code>

<span class="ma-tag">Diabetes-related</span><span class="ma-tag">Aging</span><span class="ma-tag">Plantar force</span>

| | |
|---|---|
| **Taxonomy cells** | E3 (type 2 diabetes, 37); C3 (controls aged 55-75, 49); M3 |
| **Subjects** | 86 (37 type 2 diabetes, 49 controls; Pedar data for 26) |
| **Ages** | 55-75 y |
| **Status** | catalogued (2026-12-14) |
| **License** | CC BY 4.0 (PhysioNet page, read 2026-12-14; re-verify at fetch) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("cerebral_vasoreg_diabetes")
ds.info   # recipe: get_data() explains the route
```

## License and access

- **License**: CC BY 4.0 (PhysioNet page, read 2026-12-14; re-verify at fetch)
- **Redistribution**: unknown
- **Access route**: direct download (PhysioNet open access)
- **Source**: <https://doi.org/10.13026/m40k-4758>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: cerebral_vasoreg_diabetes
- **family**: imu
- **MoveAtlas cells**: E3 (type 2 diabetes, 37); C3 (controls aged 55-75, 49); M3
- **n_subjects**: 86 (37 type 2 diabetes, 49 controls; Pedar data for 26)
- **signal**: Pedar in-shoe plantar pressure during walking; force-plate centre of pressure during sit-to-stand
- **license**: CC BY 4.0 (PhysioNet page, read 2026-12-14; re-verify at fetch); redistribution: unknown
- **access**: direct download (PhysioNet open access)
- **link**: https://doi.org/10.13026/m40k-4758

# Psorcast In-Clinic Validation, public release (Synapse syn26840742)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "Psorcast In-Clinic Validation, public release (Synapse syn26840742)",
 "description": "Psorcast In-Clinic Validation, public release (Synapse syn26840742). MoveAtlas imu family. 104 (79 psoriatic arthritis, 16 psoriasis, 9 controls; per the article) subjects. licence none stated.",
 "identifier": "https://www.synapse.org/#!Synapse:syn26840742",
 "license": "none stated (NYU Data Catalog 'Free to All', Synapse project metadata; read 2026-12-14)",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "E5 Dermatologic",
  "E4 Musculoskeletal",
  "C1 Normal adult movement",
  "M2 Inertial (IMU)"
 ],
 "url": "https://www.synapse.org/#!Synapse:syn26840742",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-recipe">recipe</span>&nbsp; <code>psorcast_inclinic</code>

<span class="ma-tag">Dermatologic</span><span class="ma-tag">Musculoskeletal</span><span class="ma-tag">Normal adult movement</span><span class="ma-tag">Inertial (IMU)</span>

| | |
|---|---|
| **Taxonomy cells** | E5 (psoriatic arthritis, 79; psoriasis, 16); E4 context (inflammatory arthritis); C1 (healthy controls, 9); M2 |
| **Subjects** | 104 (79 psoriatic arthritis, 16 psoriasis, 9 controls; per the article) |
| **Ages** | adults |
| **Status** | catalogued (2026-12-14) |
| **License** | none stated (NYU Data Catalog 'Free to All', Synapse project metadata; read 2026-12-14) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("psorcast_inclinic")
ds.info   # recipe: get_data() explains the route
```

## License and access

- **License**: none stated (NYU Data Catalog 'Free to All', Synapse project metadata; read 2026-12-14)
- **Redistribution**: unknown
- **Access route**: synapse syn26840742 (free account)
- **Source**: <https://www.synapse.org/#!Synapse:syn26840742>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: psorcast_inclinic
- **family**: imu
- **MoveAtlas cells**: E5 (psoriatic arthritis, 79; psoriasis, 16); E4 context (inflammatory arthritis); C1 (healthy controls, 9); M2
- **n_subjects**: 104 (79 psoriatic arthritis, 16 psoriasis, 9 controls; per the article)
- **signal**: smartphone accelerometer and gyroscope during a 30-second walk and a jar-open arm rotation
- **license**: none stated (NYU Data Catalog 'Free to All', Synapse project metadata; read 2026-12-14); redistribution: unknown
- **access**: synapse syn26840742 (free account)
- **link**: https://www.synapse.org/#!Synapse:syn26840742

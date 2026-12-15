# ECG, IMUs and foot plantar pressure signals for gait and health monitoring (IEEE DataPort f4jr-k711)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "ECG, IMUs and foot plantar pressure signals for gait and health monitoring (IEEE DataPort f4jr-k711)",
 "description": "ECG, IMUs and foot plantar pressure signals for gait and health monitoring (IEEE DataPort f4jr-k711). MoveAtlas imu family. licence CC BY.",
 "identifier": "https://doi.org/10.21227/f4jr-k711",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "imu",
  "E3 Diabetes-related",
  "D4 Neuropathies",
  "C1 Normal adult movement",
  "M2 Inertial (IMU)",
  "M3 Plantar force"
 ],
 "url": "https://doi.org/10.21227/f4jr-k711",
 "isAccessibleForFree": false,
 "measurementTechnique": "imu",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-imu">imu</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-barrier">barrier</span>&nbsp; <code>ieee_dpn_gait_ecg</code>

<span class="ma-tag">Diabetes-related</span><span class="ma-tag">Neuropathies</span><span class="ma-tag">Normal adult movement</span><span class="ma-tag">Inertial (IMU)</span><span class="ma-tag">Plantar force</span>

| | |
|---|---|
| **Taxonomy cells** | E3 (diabetic peripheral and cardiac autonomic neuropathy); D4 (diabetic peripheral neuropathy); C1 (participants without neuropathy); M2, M3 |
| **Subjects** | not stated on the page |
| **Status** | documented access barrier (2026-12-14) |
| **License** | CC BY (IEEE DataPort page, read 2026-12-14); IEEE DataPort subscription required |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("ieee_dpn_gait_ecg")
ds.info   # barrier: get_data() explains the route
```

## License and access

- **License**: CC BY (IEEE DataPort page, read 2026-12-14); IEEE DataPort subscription required
- **Redistribution**: no
- **Access route**: IEEE DataPort subscription; raw signals on request to the author
- **Source**: <https://doi.org/10.21227/f4jr-k711>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: ieee_dpn_gait_ecg
- **family**: imu
- **MoveAtlas cells**: E3 (diabetic peripheral and cardiac autonomic neuropathy); D4 (diabetic peripheral neuropathy); C1 (participants without neuropathy); M2, M3
- **n_subjects**: not stated on the page
- **signal**: feature-level data from thigh and shank IMUs, in-shoe plantar pressure and ECG during walking
- **license**: CC BY (IEEE DataPort page, read 2026-12-14); IEEE DataPort subscription required; redistribution: no
- **access**: IEEE DataPort subscription; raw signals on request to the author
- **link**: https://doi.org/10.21227/f4jr-k711

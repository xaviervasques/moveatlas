# MODMA multi-modal open dataset for mental-disorder analysis, speech set (UK Data Service ReShare 854301)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "MODMA multi-modal open dataset for mental-disorder analysis, speech set (UK Data Service ReShare 854301)",
 "description": "MODMA multi-modal open dataset for mental-disorder analysis, speech set (UK Data Service ReShare 854301). MoveAtlas auxdata family. 52 in the speech set (23 MDD, 29 controls) subjects. licence speech archive: UK Data Service End User Licence.",
 "identifier": "https://doi.org/10.5255/UKDA-SN-854301",
 "license": "https://creativecommons.org/licenses/by/4.0/",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "auxdata",
  "E7 Psychiatric",
  "C1 Normal adult movement",
  "M11 Voice / writing"
 ],
 "url": "https://doi.org/10.5255/UKDA-SN-854301",
 "isAccessibleForFree": false,
 "measurementTechnique": "auxdata",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-auxdata">auxdata</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-recipe">recipe</span>&nbsp; <code>modma_audio</code>

<span class="ma-tag">Psychiatric</span><span class="ma-tag">Normal adult movement</span><span class="ma-tag">Voice / writing</span>

| | |
|---|---|
| **Taxonomy cells** | E7 (major depressive disorder, outpatients, 23); C1 (controls, 29); M11 |
| **Subjects** | 52 in the speech set (23 MDD, 29 controls) |
| **Ages** | adults |
| **Status** | catalogued (2026-12-14) |
| **License** | speech archive: UK Data Service End User Licence (registered users); EEG files CC BY 4.0 (read 2026-12-14) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("modma_audio")
ds.info   # recipe: get_data() explains the route
```

## License and access

- **License**: speech archive: UK Data Service End User Licence (registered users); EEG files CC BY 4.0 (read 2026-12-14)
- **Redistribution**: no
- **Access route**: UK Data Service account (registration) and End User Licence for the speech archive
- **Source**: <https://doi.org/10.5255/UKDA-SN-854301>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: modma_audio
- **family**: auxdata
- **MoveAtlas cells**: E7 (major depressive disorder, outpatients, 23); C1 (controls, 29); M11
- **n_subjects**: 52 in the speech set (23 MDD, 29 controls)
- **signal**: interview, reading and picture-description speech
- **license**: speech archive: UK Data Service End User Licence (registered users); EEG files CC BY 4.0 (read 2026-12-14); redistribution: no
- **access**: UK Data Service account (registration) and End User Licence for the speech archive
- **link**: https://doi.org/10.5255/UKDA-SN-854301

# Androids Corpus: read and interview speech in depression

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "Androids Corpus: read and interview speech in depression",
 "description": "Androids Corpus: read and interview speech in depression. MoveAtlas auxdata family. licence no licence; terms of use: academic non-commercial research o.",
 "identifier": "https://github.com/androidscorpus/data",
 "license": "no licence; terms of use: academic non-commercial research only, no further distribution (repository page, read 2026-12-",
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
 "url": "https://github.com/androidscorpus/data",
 "isAccessibleForFree": false,
 "measurementTechnique": "auxdata",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-auxdata">auxdata</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-recipe">recipe</span>&nbsp; <code>androids_depression_corpus</code>

<span class="ma-tag">Psychiatric</span><span class="ma-tag">Normal adult movement</span><span class="ma-tag">Voice / writing</span>

| | |
|---|---|
| **Taxonomy cells** | E7 (depression, diagnosed patients); C1 (controls); M11 |
| **Subjects** | about 118 speakers (reading task 112: 58 patients, 54 controls; interview task 116: 64 patients, 52 controls) |
| **Ages** | adults |
| **Status** | catalogued (2026-12-14) |
| **License** | no licence; terms of use: academic non-commercial research only, no further distribution (repository page, read 2026-12-14) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("androids_depression_corpus")
ds.info   # recipe: get_data() explains the route
```

## License and access

- **License**: no licence; terms of use: academic non-commercial research only, no further distribution (repository page, read 2026-12-14)
- **Redistribution**: no
- **Access route**: github androidscorpus/data: Dropbox link under terms of use (EULA accepted by downloading)
- **Source**: <https://github.com/androidscorpus/data>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: androids_depression_corpus
- **family**: auxdata
- **MoveAtlas cells**: E7 (depression, diagnosed patients); C1 (controls); M11
- **n_subjects**: about 118 speakers (reading task 112: 58 patients, 54 controls; interview task 116: 64 patients, 52 controls)
- **signal**: read and interview speech (WAV)
- **license**: no licence; terms of use: academic non-commercial research only, no further distribution (repository page, read 2026-12-14); redistribution: no
- **access**: github androidscorpus/data: Dropbox link under terms of use (EULA accepted by downloading)
- **link**: https://github.com/androidscorpus/data

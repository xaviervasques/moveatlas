# Bridge2AI-Voice: voice dataset linked to health information, v4.0.0 (PhysioNet)

```{raw} html
<script type="application/ld+json">
{
 "@context": "https://schema.org",
 "@type": "Dataset",
 "name": "Bridge2AI-Voice: voice dataset linked to health information, v4.0.0 (PhysioNet)",
 "description": "Bridge2AI-Voice: voice dataset linked to health information, v4.0.0 (PhysioNet). MoveAtlas auxdata family. 1,370 participants, all cohorts (48,226 recordings) subjects. licence Bridge2AI Voice Registered Access License.",
 "identifier": "https://doi.org/10.13026/hh2a-kn84",
 "license": "Bridge2AI Voice Registered Access License (PhysioNet page, read 2026-12-14)",
 "sdPublisher": {
  "@type": "Organization",
  "name": "MoveAtlas"
 },
 "keywords": [
  "auxdata",
  "E7 Psychiatric",
  "M11 Voice / writing"
 ],
 "url": "https://doi.org/10.13026/hh2a-kn84",
 "isAccessibleForFree": false,
 "measurementTechnique": "auxdata",
 "includedInDataCatalog": {
  "@type": "DataCatalog",
  "name": "MoveAtlas"
 }
}
</script>
```

<span class="ma-fam ma-auxdata">auxdata</span>&nbsp; <span class="ma-badge ma-catalogued">catalogued</span>&nbsp; <span class="ma-badge ma-barrier">barrier</span>&nbsp; <code>bridge2ai_voice</code>

<span class="ma-tag">Psychiatric</span><span class="ma-tag">Voice / writing</span>

| | |
|---|---|
| **Taxonomy cells** | E7 (mood and psychiatric disorder cohort); M11 |
| **Subjects** | 1,370 participants, all cohorts (48,226 recordings) |
| **Ages** | adults |
| **Status** | documented access barrier (2026-12-14) |
| **License** | Bridge2AI Voice Registered Access License (PhysioNet page, read 2026-12-14) |

Cell codes are defined on the {doc}`taxonomy page </taxonomy>`.

## How to load

```python
import moveatlas
ds = moveatlas.dataset("bridge2ai_voice")
ds.info   # barrier: get_data() explains the route
```

## License and access

- **License**: Bridge2AI Voice Registered Access License (PhysioNet page, read 2026-12-14)
- **Redistribution**: no
- **Access route**: credentialed PhysioNet access and signed DUA; raw audio through the access committee (Synapse)
- **Source**: <https://doi.org/10.13026/hh2a-kn84>

## Data card

The dataset's card, factual lines; the full card with its verification dates, download journal and processing notes is in the repository.

- **dataset**: bridge2ai_voice
- **family**: auxdata
- **MoveAtlas cells**: E7 (mood and psychiatric disorder cohort); M11
- **n_subjects**: 1,370 participants, all cohorts (48,226 recordings)
- **signal**: derived voice features (spectrograms, MFCC, pitch), no raw audio
- **license**: Bridge2AI Voice Registered Access License (PhysioNet page, read 2026-12-14); redistribution: no
- **access**: credentialed PhysioNet access and signed DUA; raw audio through the access committee (Synapse)
- **link**: https://doi.org/10.13026/hh2a-kn84

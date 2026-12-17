# Documents and tables of the MoveAtlas repository

The documentation for users is the website: <https://xaviervasques.github.io/moveatlas-site/>.
This folder holds the reference documents and the tables behind it.

## Documents

| file | what it is |
|---|---|
| [RECORD_FORMAT.md](RECORD_FORMAT.md) | the file format of a harmonized record |
| [MANIFEST_SCHEMA.md](MANIFEST_SCHEMA.md) | the columns of the manifests and the fields of the records, family by family |
| [PRIVACY_GATE.md](PRIVACY_GATE.md) | the privacy and licence checks applied before a release |
| [ACCESS_BARRIERS_CASES.md](ACCESS_BARRIERS_CASES.md) | thirteen cases of data that could not be obtained or used as described |
| [hunt_confirmed_absences.md](hunt_confirmed_absences.md) | signs and diseases without open data |
| [search_protocol.md](search_protocol.md) | how datasets were searched, with the terms and the dates |
| [multimodal_fog_mapping.md](multimodal_fog_mapping.md) | channel mapping of the `multimodal_fog` dataset |

The dated search reports behind the protocol: [1 September 2026](HUNT_2026-09-01.md),
[animal models](HUNT_ANIMAL_2026-09-01.md), [4 September](HUNT_CLOSING_2026-09-04.md),
[5 September](HUNT_DEEPDIVE_2026-09-05.md), [14 December](HUNT_COMORBIDITY_2026-12-14.md).
Remarks on project logistics were removed from them before publication; the findings and
the dates are unchanged.

## Tables

| file | one row per |
|---|---|
| `datasets_index.csv` | dataset of the catalogue |
| `license_matrix.csv` | dataset: licence and what it allows |
| `phenotype_index.csv` | dataset and clinical cell, with the level of the link |
| `demographics_summary.csv`, `demographics.csv` | harmonized dataset: age and sex, with the source quotes |
| `mask_statistics.csv` | family and dataset: records, hours, usable share of the signal |
| `zenodo_corpus_index.csv` | published Zenodo record |
| `interventions.csv` | dataset with a treatment or a stimulation |
| `hpo_movement_terms.csv` | term of the Human Phenotype Ontology, with its cells |
| `access_log.csv` | acquisition event: date, channel, outcome |
| `citations.csv`, `citations.bib` | publication to cite |

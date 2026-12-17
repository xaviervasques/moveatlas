<div align="center">

<a href="https://xaviervasques.github.io/moveatlas-site/">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="site/source/_static/logo_dark.svg">
<img alt="MoveAtlas" src="site/source/_static/logo_light.svg" width="420">
</picture>
</a>

**The open atlas of movement data, human and animal**

[![Tests](https://github.com/xaviervasques/moveatlas/actions/workflows/ci.yml/badge.svg)](https://github.com/xaviervasques/moveatlas/actions/workflows/ci.yml)
[![Website](https://img.shields.io/badge/website-online-2a78d6)](https://xaviervasques.github.io/moveatlas-site/)
[![Corpus DOI](https://img.shields.io/badge/corpus-10.5281%2Fzenodo.22810707-1baf7a)](https://doi.org/10.5281/zenodo.22810707)
[![Code licence](https://img.shields.io/badge/code-BSD--3--Clause-eb6834)](https://github.com/xaviervasques/moveatlas/blob/main/LICENSE)

### [Open the MoveAtlas website](https://xaviervasques.github.io/moveatlas-site/)

[Getting started](https://xaviervasques.github.io/moveatlas-site/getting_started.html) |
[User guide](https://xaviervasques.github.io/moveatlas-site/user_guide.html) |
[Examples](https://xaviervasques.github.io/moveatlas-site/auto_examples/index.html) |
[Datasets](https://xaviervasques.github.io/moveatlas-site/dataset_summary.html) |
[API](https://xaviervasques.github.io/moveatlas-site/api.html) |
[Cite](https://xaviervasques.github.io/moveatlas-site/cite.html)

<a href="https://xaviervasques.github.io/moveatlas-site/">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="site/source/_static/readme/home_dark.png">
<img alt="Home page of the MoveAtlas website: the catalogue and the harmonized corpus in numbers" src="site/source/_static/readme/home.png" width="850">
</picture>
</a>

</div>

## What is MoveAtlas?

Data on human movement and movement disorders are scattered across dozens of
repositories, in different formats and under different licences. MoveAtlas
brings them into **one catalogue**, says **which ones you can obtain and how**,
and serves the harmonized ones in **one format through one Python package**.
It is for clinicians, researchers and engineers who look for data on tremor,
dystonia, Parkinson's disease, gait, or normal movement.

- **196 datasets catalogued** (185 human, 11 animal), each with its own
  page: who was recorded, with which sensors, under which licence.
- **59 of them harmonized** into six families: pose, inertial sensors,
  force, surface EMG, EEG and silhouettes. Together, **314,417 records**.
- **50 of these load in one call**, from 68 open Zenodo records.

## The website: documentation, tutorials and examples

Everything is explained on **[xaviervasques.github.io/moveatlas-site](https://xaviervasques.github.io/moveatlas-site/)**. You can browse the
catalogue there without installing anything.

| You want to | Open |
|---|---|
| Find a dataset by disease, sign, sensor, licence or access | [Datasets](https://xaviervasques.github.io/moveatlas-site/dataset_summary.html): a table of all 196 datasets to filter, sort and export |
| Read about one dataset before using it | [Dataset pages](https://xaviervasques.github.io/moveatlas-site/datasets/index.html): subjects, licence, access, how to load it, references |
| Load your first data | [Getting started](https://xaviervasques.github.io/moveatlas-site/getting_started.html): installation and a first dataset in three lines |
| Follow a full tutorial | [User guide](https://xaviervasques.github.io/moveatlas-site/user_guide.html): one complete walk per access case, the record format, subject-level evaluation |
| Start from working code | [Examples](https://xaviervasques.github.io/moveatlas-site/auto_examples/index.html): 29 worked examples with their figures, each to download as a notebook or a script |
| See what movement data look like | [Modalities](https://xaviervasques.github.io/moveatlas-site/modalities.html) and [Corpus statistics](https://xaviervasques.github.io/moveatlas-site/statistics.html) |
| Know what is covered and what is missing | [Taxonomy](https://xaviervasques.github.io/moveatlas-site/taxonomy.html): the clinical signs, and those without open data |
| Solve a problem | [Troubleshooting](https://xaviervasques.github.io/moveatlas-site/troubleshooting.html) and the [API reference](https://xaviervasques.github.io/moveatlas-site/api.html) |

A few pages of the site (click to open them):

<table>
<tr>
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/dataset_summary.html"><picture><source media="(prefers-color-scheme: dark)" srcset="site/source/_static/readme/datasets_dark.png"><img alt="The table of all datasets, with a filter box and an export button" src="site/source/_static/readme/datasets.png"></picture></a><br><b>Find a dataset.</b> Filter the whole catalogue and export your selection.</td>
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/datasets/modys_video.html"><picture><source media="(prefers-color-scheme: dark)" srcset="site/source/_static/readme/dataset_page_dark.png"><img alt="The page of one dataset: key facts, licence, how to load it" src="site/source/_static/readme/dataset_page.png"></picture></a><br><b>Read its page.</b> Key facts, licence, access and the code that loads it.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/auto_examples/index.html"><picture><source media="(prefers-color-scheme: dark)" srcset="site/source/_static/readme/examples_dark.png"><img alt="The gallery of worked examples" src="site/source/_static/readme/examples.png"></picture></a><br><b>Pick an example.</b> From a first plot to a cross-patient study.</td>
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/auto_examples/02_first_look/plot_force_gait.html"><picture><source media="(prefers-color-scheme: dark)" srcset="site/source/_static/readme/example_page_dark.png"><img alt="An example page: code, its figure and the download buttons" src="site/source/_static/readme/example_page.png"></picture></a><br><b>Run it yourself.</b> Code, figure, and a notebook to download.</td>
</tr>
</table>

## Quick start

Python 3.9 or later:

```bash
pip install git+https://github.com/xaviervasques/moveatlas.git
```

```python
import moveatlas

moveatlas.list_datasets()                  # the catalogue, with how to access each dataset

ds = moveatlas.dataset("modys_video")      # video pose in dyskinetic cerebral palsy, 2.8 MB
records, meta = ds.get_data()              # downloaded once, verified, kept in a local cache
meta.head()                                # one row per record
moveatlas.to_frame(records[0]).head()      # one record as a pandas DataFrame
```

Some datasets are large: the page of a dataset links to its Zenodo record, which
gives the size. `get_data(subjects=[...])` loads a few subjects.
[Getting started](https://xaviervasques.github.io/moveatlas-site/getting_started.html) explains each line.

On the command line: `moveatlas list`, `moveatlas info modys_video`,
`moveatlas --help`.

## Can I get this dataset?

Every dataset has one of three access cases:

| case | what it means | what you do |
|---|---|---|
| `hosted` | the licence allows sharing: MoveAtlas serves it | `moveatlas.dataset(id).get_data()` |
| `recipe` | you get it from its original source, and MoveAtlas harmonizes it on your machine where a pipeline exists | `moveatlas.recipe(id)` shows the steps |
| `barrier` | access needs a human step, such as an application, or is not possible today | the dataset page gives the route |

Barriers are documented, not hidden: see the
[casebook](docs/ACCESS_BARRIERS_CASES.md) and the
[phenotypes without open data](docs/hunt_confirmed_absences.md).

## Cite

Please cite **the source paper of every dataset you use** (each dataset page gives
its BibTeX) and the MoveAtlas corpus:

```bibtex
@misc{moveatlas_corpus,
  author    = {Vasques, Xavier},
  title     = {MoveAtlas harmonized corpus, release 2},
  version   = {2.0},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25151547},
}
```

To cite the software, see `CITATION.cff`. The reference of the data descriptor
will be added here once it is published.

## Questions and contributions

- A question, an error, a dataset to add:
  [open an issue](https://github.com/xaviervasques/moveatlas/issues).
- To contribute a dataset or a correction: [CONTRIBUTING.md](CONTRIBUTING.md) and
  [Submit a dataset](https://xaviervasques.github.io/moveatlas-site/submit_dataset.html).

## Licences

The code is BSD-3-Clause ([LICENSE](LICENSE)). Each dataset keeps the licence of its
source. Datasets whose licence forbids redistribution are never deposited: they are
catalogued with their access route.

<details>
<summary><b>For developers: repository layout, records and checks</b></summary>

```
moveatlas/     the package: registry, record store, frames, splits, paradigms
datasets/      one data card and one acquisition journal per dataset
docs/          design documents, the generated indexes, the casebook
configs/       the six canonical contracts, one YAML per family
tools/         the pipeline: fetch, ingest, canonical, registry, release
site/          the sources of the website
tests/         the test suite, which runs without the corpus
```

**Records.** A record is a self-describing container: a zip with the `.npz`
extension holding one `.npy` member per array and a `meta.json` header, format
`moveatlas-record/1` ([docs/RECORD_FORMAT.md](docs/RECORD_FORMAT.md)). It opens
with numpy alone and executes no code on load. Native sampling rates and units are
preserved; where a source declares no unit, the record says `unknown` rather than
guessing.

**Checks.** `python -m pytest -q` runs the tests. Three gates at the root exit
non-zero on a gap: `validate_canonical.py` (contract conformity), `release_lint.py`
(privacy and licence) and `launch_dryrun.py` (a stranger's install path).

**The pipeline.** `tools/` is the provenance record, not a runnable pipeline. Every
script is the one that produced what this repository describes, but the scripts read
and write `datasets/<family>/<id>/raw/` and `processed/`, which this tree does not
carry, and they resolve the repository root from their own location. Read them as
the method; to run one again, place it at the root of a tree that holds the corpus.

**The website** is built from `site/` and published in
[moveatlas-site](https://github.com/xaviervasques/moveatlas-site).

</details>

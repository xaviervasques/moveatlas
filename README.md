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
[![Software DOI](https://img.shields.io/badge/software-10.5281%2Fzenodo.25377270-1baf7a)](https://doi.org/10.5281/zenodo.25377270)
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

Recordings of human movement are scattered across dozens of repositories, in
different formats and under different licences. MoveAtlas brings them into **one
catalogue**, says **which ones you can obtain and how**, and serves the harmonized
ones in **one format through one Python package**.

It covers movement disorders, hypokinetic (Parkinson's disease, freezing of gait) and
hyperkinetic (tremor, dystonia, chorea, tics), other neurological conditions such as
stroke and ataxia, and **normal movement** at every age. With it you can find data, load
them as pandas tables, plot and compare recordings, extract features, and train and test
machine-learning models with splits that keep each person on one side. It is for
clinicians, researchers, data scientists, engineers and students.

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
| Load your first data | [Getting started](https://xaviervasques.github.io/moveatlas-site/getting_started.html): installation and a first script |
| Follow a full tutorial | [User guide](https://xaviervasques.github.io/moveatlas-site/user_guide.html): from installation to a first model, with the output and the figure of every step |
| Start from working code | [Examples](https://xaviervasques.github.io/moveatlas-site/auto_examples/index.html): 29 worked examples with their figures, each to copy, or to download as a notebook or a script |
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

## Install

Python 3.9 or later. A separate environment keeps your other projects unchanged. With
conda or [miniforge](https://conda-forge.org/download/):

```bash
conda create -n moveatlas python=3.11
conda activate moveatlas
pip install git+https://github.com/xaviervasques/moveatlas.git
pip install matplotlib        # for the figures
```

<details>
<summary>Without conda</summary>

```bash
python -m venv moveatlas-env
source moveatlas-env/bin/activate        # Windows: moveatlas-env\Scripts\activate
pip install git+https://github.com/xaviervasques/moveatlas.git
pip install matplotlib
```

</details>

## A first script

Copy this into a file, for example `test.py`, and run `python test.py`:

```python
import matplotlib.pyplot as plt
import pandas as pd

import moveatlas

# the catalogue, as a table
catalogue = pd.DataFrame(moveatlas.list_datasets())
print(catalogue[["id", "family", "access_case"]].head())

# one dataset: video pose in dyskinetic cerebral palsy, 2.8 MB
records, meta = moveatlas.dataset("modys_video").get_data()
print(len(records), "records")
print(meta[["subject_ns", "modality", "n_frames"]].head())

# one record as a table: the position of each joint, frame by frame
table = moveatlas.to_frame(records[0])
print(table.iloc[:5, :4].round(3))

# one frame as a picture
moveatlas.viz.plot_skeleton(records[0], frame=100)
plt.show()
```

It prints:

```text
                   id   family access_case
0           cdystonia  auxdata      hosted
1       kaggle_spiral  auxdata      recipe
2          nqmitcsxpd  auxdata      hosted
3     tappy_keystroke  auxdata      hosted
4  uci_parkinson_voix  auxdata      hosted
94 records
  subject_ns modality  n_frames
0  modys:001     pose       501
1  modys:002     pose       501
2  modys:003     pose       501
3  modys:004     pose       501
4  modys:005     pose       501
joint pelvis        neck       
axis       x    y      x      y
frame                          
0        0.0 -0.0  0.386  0.906
1        0.0 -0.0  0.379  0.899
2        0.0 -0.0  0.374  0.897
3        0.0 -0.0  0.371  0.904
4        0.0 -0.0  0.369  0.909
```

and draws one frame of the first recording, a person with dyskinetic cerebral palsy
described by joint positions only:

<picture>
<source media="(prefers-color-scheme: dark)" srcset="site/source/_static/guide/quickstart_dark.png">
<img alt="One frame of the recording drawn as a skeleton" src="site/source/_static/guide/quickstart.png" width="180">
</picture>

A script shows only what you ask it to show, hence `print(...)` and `plt.show()`; a
notebook shows the last line of a cell by itself. The [user guide](https://xaviervasques.github.io/moveatlas-site/user_guide.html)
continues from here.

Some datasets are large, up to several GB: the page of a dataset links to its Zenodo
record, which gives the size. `get_data(subjects=[...])` loads a few subjects.

On the command line: `moveatlas list`, `moveatlas info modys_video`,
`moveatlas --help`.

## Can I get this dataset?

Every dataset has one of three access cases:

| case | what it means | what you do |
|---|---|---|
| `hosted` | the licence allows sharing: MoveAtlas serves it | `moveatlas.dataset(id).get_data()` |
| `recipe` | you get it from its original source, and MoveAtlas harmonizes it on your machine where a pipeline exists | `moveatlas.recipe(id)` shows the steps |
| `barrier` | access needs a human step, such as an application, or is not possible today | the dataset page gives the route |

Two documents list what could not be obtained: the
[casebook](docs/ACCESS_BARRIERS_CASES.md) and the
[phenotypes without open data](docs/hunt_confirmed_absences.md).

## Cite

Please cite **the source paper of every dataset you use** (each dataset page gives
its BibTeX), and MoveAtlas with the entries that apply.

The harmonized data:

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

The article, not published yet (this entry will be replaced by the final reference):

```bibtex
@unpublished{moveatlas_article,
  author = {Vasques, Xavier and Oullier, Olivier and Cif, Laura},
  title  = {A phenotype-indexed catalogue and harmonized corpus of normal
            and disordered movement recordings},
  year   = {2026},
  note   = {Manuscript in preparation},
}
```

The Python package (also in [CITATION.cff](CITATION.cff)):

```bibtex
@software{moveatlas,
  author  = {Vasques, Xavier},
  title   = {MoveAtlas: the open atlas of movement data, human and animal},
  version = {0.1.0},
  year    = {2026},
  publisher = {Zenodo},
  doi     = {10.5281/zenodo.25377271},
  url     = {https://github.com/xaviervasques/moveatlas},
}
```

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
docs/          reference documents and tables (see docs/README.md)
configs/       the format of each family of signal, one YAML per family
tools/         the scripts that built the corpus, by step
analysis/      the analyses of the data descriptor, with their results
site/          the sources of the website
tests/         the test suite, which runs without the corpus
```

**Records.** A record is a self-describing container: a zip with the `.npz`
extension holding one `.npy` member per array and a `meta.json` header, format
`moveatlas-record/1` ([docs/RECORD_FORMAT.md](docs/RECORD_FORMAT.md)). It opens
with numpy alone and executes no code on load. Native sampling rates and units are
preserved; where a source declares no unit, the record says `unknown` rather than
guessing.

**Checks.** `python -m pytest -q` runs the tests. `validate_canonical.py` checks that the
records follow the format of their family; `tools/release/release_lint.py` checks the
licence and the privacy rules of a release.

**Scripts.** `tools/` holds the scripts that downloaded and harmonized the datasets, as a
record of the method. They read and write `datasets/<family>/<id>/raw/` and `processed/`,
which this repository does not carry. `analysis/` holds the scripts that compute the
numbers, tables and figures of the data descriptor, the tables of the freeze they read and
their results ([analysis/README.md](analysis/README.md)).

**The website** is built from `site/` and published in
[moveatlas-site](https://github.com/xaviervasques/moveatlas-site).

</details>

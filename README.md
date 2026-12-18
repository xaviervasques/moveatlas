<div align="center">

<a href="https://xaviervasques.github.io/moveatlas-site/">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="_static/logo_dark.svg">
<img alt="MoveAtlas" src="_static/logo_light.svg" width="420">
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
<source media="(prefers-color-scheme: dark)" srcset="_static/readme/home_dark.png">
<img alt="Home page of the MoveAtlas website: the catalogue and the harmonized corpus in numbers" src="_static/readme/home.png" width="850">
</picture>
</a>

</div>

## You are in the repository of the website

This repository only holds the built web pages of MoveAtlas. Clicking a file here
shows its code, not the page. **To read the site, open
[xaviervasques.github.io/moveatlas-site](https://xaviervasques.github.io/moveatlas-site/).**

MoveAtlas is an open catalogue of 196 movement datasets, human and animal,
with a Python package that loads the harmonized ones in one format. The website is
its documentation: the catalogue to browse, tutorials, worked examples and the API
reference.

## What you will find on the website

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
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/dataset_summary.html"><picture><source media="(prefers-color-scheme: dark)" srcset="_static/readme/datasets_dark.png"><img alt="The table of all datasets, with a filter box and an export button" src="_static/readme/datasets.png"></picture></a><br><b>Find a dataset.</b> Filter the whole catalogue and export your selection.</td>
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/datasets/modys_video.html"><picture><source media="(prefers-color-scheme: dark)" srcset="_static/readme/dataset_page_dark.png"><img alt="The page of one dataset: key facts, licence, how to load it" src="_static/readme/dataset_page.png"></picture></a><br><b>Read its page.</b> Key facts, licence, access and the code that loads it.</td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/auto_examples/index.html"><picture><source media="(prefers-color-scheme: dark)" srcset="_static/readme/examples_dark.png"><img alt="The gallery of worked examples" src="_static/readme/examples.png"></picture></a><br><b>Pick an example.</b> From a first plot to a cross-patient study.</td>
<td width="50%" valign="top"><a href="https://xaviervasques.github.io/moveatlas-site/auto_examples/02_first_look/plot_force_gait.html"><picture><source media="(prefers-color-scheme: dark)" srcset="_static/readme/example_page_dark.png"><img alt="An example page: code, its figure and the download buttons" src="_static/readme/example_page.png"></picture></a><br><b>Run it yourself.</b> Code, figure, and a notebook to download.</td>
</tr>
</table>

## Where is the code?

The Python package, the data cards and the sources of this website are in
**[xaviervasques/moveatlas](https://github.com/xaviervasques/moveatlas)**. The pages here are generated from it: please
report errors and propose changes [there](https://github.com/xaviervasques/moveatlas/issues), not in this repository.

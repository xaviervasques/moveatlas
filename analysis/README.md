# Analyses of the data descriptor

This directory holds the scripts that compute the numbers, tables and figures of the MoveAtlas data
descriptor, the tables they read, and their results. The descriptor refers to the freeze of
14 December 2026, released as version 0.1.0 of this repository; this directory ships from version 0.1.1.

## Layout

- `*.py`: the analyses. `common.py` holds the paths and the readers of the record containers,
  `style.py` the figure style.
- `inputs/`: what the analyses read and a clone does not otherwise carry. These are the family manifests
  of the freeze (`manifests/`), the counts, acquisition outcomes and published records of the freeze
  (`freeze_numbers.json`, `table_inventory.csv`, `table_records.csv`), and the demographic statements of
  the harmonized datasets with their classification (`demographics_public.csv`,
  `demographics_statements.csv`, `demographics_classified.csv`). It also holds the cell corrections of
  17 September 2026, the modality codes of the registry (`registry_cells.csv`) and the reference library
  of the descriptor (`refs.json`, `citations_new.csv`).
- `results/`: the outputs, as the scripts below write them from a clone of version 0.1.1.

## Tables of the descriptor

| File in `results/tables/` | Descriptor |
|---|---|
| `table1_modalities.csv` | Table 1 |
| `table2_sources.csv` | Table 2 |
| `table3_families.csv` | Table 3 |
| `table4_screens.csv` | Table 4 |
| `table5_access.csv` | Table 5 |
| `S1_catalogue.csv` | Supplementary Table 1 |
| `S2_harmonized.csv` | Supplementary Table 2 |
| `S3_cells.csv` | Supplementary Table 3 |
| `S4_corrections.csv` | Supplementary Table 4 |
| `S5_records.csv` | Supplementary Table 5 |
| `S6_known_issues.csv` | Supplementary Table 6 (summary by dataset and verdict) |
| `S6_records_imu.csv`, `S6_records_force.csv`, `S6_records_eeg.csv`, `S6_records_emg.csv`, `S6_records_pose.csv` | Supplementary Table 6, every trace and record outside its band (and, for pose, without valid frames), with its value |
| `S7_geometry.csv` | Supplementary Table 7 |
| `S8_time_alignment.csv` | Supplementary Table 8 |

The other numbers of the text are in `results/numbers_v4.json`, `results/numbers_v6.json`,
`results/modalities_v6.json` and `results/scale_flags.json`, and in `inputs/freeze_numbers.json`.

## Running

Python 3.9 or later with numpy, pandas and matplotlib, from a clone of this repository (the scripts import
the `moveatlas` package from the clone). Outputs go to `results/`, or to `$MOVEATLAS_ANALYSIS_OUT`.

From a clone alone, in this order:

```
python phenotype_index.py
python bundle.py
python paper_numbers.py
python tables.py
python s4_versions.py
python demographics.py
python modalities.py
python supplementary_7_8.py
python fig1_overview.py
python fig3_phenotype_map.py
python fig4_screens.py
python fig5_identity_access.py
```

`bundle.py` keeps the concatenated screens of `results/` when the per-dataset screens are absent.
`zenodo_versions.py` reads the public Zenodo API (no account) to refresh `results/zenodo_versions_v6.json`.

With the record containers, `datasets/<family>/<id>/processed/` under `$MOVEATLAS_CORPUS` (by default
the clone itself), the measurements on the records run first:

```
python screen.py imu        # also force, eeg, emg, pose; resumable, 150 s per run ($BUDGET)
python geometry_time.py pose
python geometry_time.py time
python geometry_time.py summary
python scale_flags.py
python examples.py          # the windows of Figure 2
python fig2_families.py
```

## Changes from the freeze

- Table 4: a pose record without valid frames carried no dimension in the screen of the freeze, and the
  18 two-dimensional ones were counted among the three-dimensional records. The dimension now comes from
  the manifest, and the table reads 187,485 records in 3D, 99 without valid frames and 2,924 in 2D, as
  the geometry analysis (`results/numbers_v6.json`, key `geometry.records_3d`) already did. The screen
  now writes the dimension for every verdict.
- Supplementary Table 1: the licences of two datasets (ataxie_kinect_dib, leuven_cp_gait) read as in
  the licence matrix of version 0.1.0.
- Supplementary Tables 7 and 8 are written by `supplementary_7_8.py`.

# Choose what to analyze with Python

The `ticn-analyze` command selects input files and readings and saves
the results to a chosen location. Complete the [Python setup](getting-started.md)
first. Start in the repository root with the Python environment active.

| Goal | Command |
| --- | --- |
| Study one stage of a bulk run | `ticn-analyze bulk` |
| Compare atom heights near a surface | `ticn-analyze layers` |
| Calculate surface energy from known values | `ticn-analyze surface-energy` |
| Repeat the original five-composition plot | `ticn-analyze legacy` |

The first three commands save a JSON text file. The last saves a folder
of results. If a file already exists, use a different name or add
`--overwrite` to replace it. Use `ticn-analyze bulk --help` to see the
options for a bulk run.

## Choose rows from one bulk log

This example uses the same TiC log as the tutorial and saves the report
under a different name.

```bash
ticn-analyze bulk 'Temp_Stab/A-Ti(C1.0,N0.0)/temp_v1.log' \
  --block 3 --cells 8 8 8 --geometry cubic-bulk \
  --start 150 --output runs/selected-tic.json
```

Count the tables in the log from 1. Within each table, count rows from 0.
Here, `--block 3 --start 150` skips the first 150 rows of the third table.
With no `--stop`, the program includes the last row. For example, adding
`--stop 160 --stride 2` would keep rows 150, 152, 154, 156 and 158.
Check the temperature, pressure and energy before deciding which rows
represent a settled crystal.

The program checks every table for missing or unexpected data. It accepts
changes in spacing and column order. If a table ends early, inspect the
log at the location in the error message.

For each sample, the program calculates the lattice parameter as
`(volume / number_of_cells) ** (1/3)`. It then reports the mean and sample
standard deviation (SD), a measure of spread. The energy is the total
potential energy of the box in eV.

Before setting `--geometry cubic-bulk`, check that the cells are cubic
and fill the box. Volume alone cannot establish this. The program rejects
the `slab` geometry because the box includes vacuum.

## Analyze layer exports

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiC' \
  --start 400 --stop 451 --output runs/layers-tic.json
```

For layers, `--start` and `--stop` refer to **file numbers**. The command
reads files 400 through 450 for layers z1 through z4. It stops before 451.
Use `--names z1 z2` for two layers or `--stride 2` for every other file.

The program groups Ti atoms (type 1) separately from C and N atoms
(types 2 and 3). It checks atom types, positions and sample counts. If
positions wrap across the edge of the box, correct them before averaging.

Open `runs/layers-tic.json` and compare the two mean heights in each layer.
Their absolute difference measures rippling. The report also gives counts
and standard deviations. Nearby atoms and successive frames can move
together, so treating every reading as independent can understate uncertainty.

By default, `legacy_width_error_angstrom` is empty (`null`). Use `--legacy`
to reproduce the original formula, whose value depends on the coordinate origin.

## Calculate surface energy

This example uses simple, invented values to make the arithmetic easy to check.

```bash
ticn-analyze surface-energy --slab-energy -90 --atoms 10 \
  --bulk-energy-per-atom -10 --area 5 --equivalent-faces \
  --output runs/surface-energy-example.json
```

The slab has 10 eV more energy than the same number of bulk atoms.
Its two faces cover 10 Å² together. Look for **1 eV/Å²** or **16.02176634 J/m²**
in the report.

The formula `(E_slab - N*e_bulk)/(2*A)` uses the area of one face and gives
a result in eV/Å². The report also gives the value in J/m². Only set
`--equivalent-faces` after checking both faces. Match the bulk and slab
composition, potential, temperature and reference state. The command
does not apply chemical potential corrections for excess atoms.

## Reproduce historical analysis

```bash
MPLBACKEND=Agg ticn-analyze legacy Temp_Stab --kind bulk --output runs/legacy-bulk
MPLBACKEND=Agg ticn-analyze legacy 'Surfaces/1k (100) Real' \
  --kind surface-100 --output runs/legacy-100
```

Choose the `--kind` value that matches the input folder.

| Kind | Dataset | Initial thermo blocks |
| --- | --- | --- |
| `bulk` | `Temp_Stab`, 300 K | 2 |
| `bulk-1k` | `Temp_Stab_1K`, 1 K | 2 |
| `surface-100` | (100) | 3 |
| `surface-110` | (110) | 3 |
| `surface-111-ti` | Ti-terminated (111) | 3 |
| `surface-111-x` | X-terminated (111) | 2 |

The old `surface-other` alias resolves only when the input folder has a recognized
surface name. For a renamed working directory, specify its orientation explicitly.
Known archive folder names reject incompatible kinds, avoiding mislabeled bulk
temperatures. Legacy mode concatenates the selected initial blocks, applies
`[150:-1]`, and uses 8×8×8 cells.
It preserves the historical decimal-comma `results.txt` and creates a plot plus
`provenance.json`. Surface plots now label the length as a legacy diagnostic that
includes vacuum. The numerical table retains the historical column names.

The scripts in the case folders use the same Python package.
Running `analyze_stability.py` replaces its three output files.
Running `analyze_surface_layers.py` adds another report to each text file.
Use the commands above with distinct output paths to keep separate copies.

## Use the Python API

```python
from pathlib import Path
from ticn_analysis.io import read_thermo
from ticn_analysis.models import Sampling
from ticn_analysis.analysis import bulk_statistics

blocks = read_thermo(Path("Temp_Stab/A-Ti(C1.0,N0.0)/temp_v1.log"))
samples = Sampling(start=150).select(blocks[2])
result = bulk_statistics(samples, cells=(8, 8, 8), geometry="cubic-bulk")
print(result.lattice_mean_angstrom)
```

Python counts from zero, so `blocks[2]` means the third table. The printed
value should match `lattice_mean_angstrom` in `runs/selected-tic.json`.

## For contributors

The functions in `src/ticn_analysis/analysis.py` return results without
printing or writing files. The command reads inputs and saves reports.
The original sampling rules are in `legacy.py`. For surface rippling,
`layers.py` selects the files and `analysis.py` calculates the mean height
and spread for each group of atoms.

Install the development tools in the active environment before running these
checks. The last command builds a wheel, an installable package for the
Python code. The simulation data stays in the repository.

```bash
python -m pip install -c requirements-lock.txt -e '.[dev]'
ruff check .
ruff format --check .
mypy
MPLBACKEND=Agg python -m unittest discover -s tests -v
python -m pip wheel --no-deps --wheel-dir dist .
```

The package uses mypy in strict mode with an exception for missing
Matplotlib type information. Tests write to temporary folders and leave
the archived results unchanged. GitHub runs the same checks on Python
3.10 and 3.12. The archive tests check reproducibility, while independent
numerical examples check the arithmetic.

JSON reports list the input paths and SHA-256 checksums, analysis settings,
and versions of Python, the package, NumPy and Matplotlib. For surface
energy, the report records the command-line inputs in the settings.

## Save the workbook comparison

```bash
mkdir -p runs
python -m ticn_analysis.workbook 'Tablitas de datos_3.xlsx' > runs/workbook-audit.json
```

This saves a new copy of the [224-cell report](../provenance/workbook-audit.json).
The shell replaces any report with the same name in `runs/`. The command
reads the values saved in Excel and leaves the workbook unchanged.
The [research data guide](research-data.md) explains the fields and walks
through the calculations for TiC.

[All guides](README.md) · [Repository guide](../README.md)

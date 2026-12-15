# Choose what to analyze with Python

I use `ticn-analyze` in a terminal to choose the input, the readings to
include and where to save the result. Complete the [README setup](../README.md)
first. Start in the repository root with your Python environment active.

| Your goal | Command |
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

I use the TiC log from the README here. If you already ran that example,
this command saves a second copy under a different name.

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

The lattice calculation is `(volume / number_of_cells) ** (1/3)` per sample,
followed by the mean and sample standard deviation (SD), a measure of spread. `--geometry cubic-bulk` declares
that you checked that the crystal has cubic cells and fills the box. Volume alone cannot verify
that declaration. Slabs are rejected because their volume includes vacuum.
Energy is total potential energy in eV, not energy per atom or formation energy.
SDs describe sample spread, not uncertainty of the mean.

## Analyze layer exports

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiC' \
  --start 400 --stop 451 --output runs/layers-tic.json
```

For layers, `--start` and `--stop` refer to **file numbers**. The command
reads files 400 through 450 for layers z1 through z4. It stops before 451.
Use `--names z1 z2` for two layers or `--stride 2` for every other file.

I group Ti atoms (type 1) separately from C and N atoms (types 2 and 3).
The program checks the types, positions and sample counts. If positions
wrap across the edge of the simulation box, correct them before averaging.

Open `runs/layers-tic.json` and compare the two mean heights in each layer.
Their absolute difference measures rippling. The report also gives counts
and standard deviations. Nearby atoms and successive frames can move together,
so counting each as an independent measurement could understate uncertainty.
I leave `legacy_width_error_angstrom` empty (`null`) by default. Use `--legacy`
only to check my old formula, whose value changes with the coordinate origin.

## Calculate surface energy

I use made-up numbers here so you can check the arithmetic by hand.

```bash
ticn-analyze surface-energy --slab-energy -90 --atoms 10 \
  --bulk-energy-per-atom -10 --area 5 --equivalent-faces \
  --output runs/surface-energy-example.json
```

The slab has 10 eV more energy than the same number of bulk atoms.
Its two faces cover 10 Å² together. Look for **1 eV/Å²** or **16.02176634 J/m²**
in the report.

The formula is `(E_slab - N*e_bulk)/(2*A)` in eV/Å² and J/m². Area is for one face.
The required flag asserts two equivalent faces. You must also check
matching composition, potential, temperature/reference state, and a suitable
surface convention. Excess-species chemical-potential corrections are not implemented.

## Reproduce historical analysis

```bash
MPLBACKEND=Agg ticn-analyze legacy Temp_Stab --kind bulk --output runs/legacy-bulk
MPLBACKEND=Agg ticn-analyze legacy 'Surfaces/1k (100) Real' \
  --kind surface-100 --output runs/legacy-100
```

Select the case explicitly:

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
I use the commands above when I want to keep separate copies.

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

I keep the calculations in `src/ticn_analysis`. The functions return results
without printing or writing files. The command reads inputs and saves reports.
I keep the original sampling rules in `legacy.py`. The optional fits in
`legacy_helpers.py` need files missing from the archive. I corrected the
optional rippling helper so it reports the spread for the right atom group.

Install the development tools in the active environment before running these
checks. The last command builds a wheel, a file you can use to install the
Python code. The simulation data stays in the repository.

```bash
python -m pip install -c requirements-lock.txt -e '.[dev]'
ruff check .
ruff format --check .
mypy
MPLBACKEND=Agg python -m unittest discover -s tests -v
python -m pip wheel --no-deps --wheel-dir dist .
```

All package modules are checked with strict mypy; external plotting/SciPy modules
without usable stubs are allowed missing imports. Tests use temporary output
locations and do not rerun simulations or modify archived results. The CI workflow
runs the same checks on Python 3.10 and 3.12. Keep both archive regression tests
and independent numerical tests: matching historical output alone can preserve a
historical mistake.

JSON reports contain input SHA-256 hashes, paths, analysis settings, package and
Python versions, and NumPy/SciPy/Matplotlib versions. Surface-energy inputs are
provided as CLI values and recorded in settings rather than as source files.

## Inspect workbook agreement

```bash
mkdir -p runs
python -m ticn_analysis.workbook 'Tablitas de datos_3.xlsx' > runs/workbook-audit.json
```

The shell replaces an existing report of the same name. This reads saved spreadsheet values without changing the
workbook or recalculating formulas. It compares 224 identifiable cells against
bulk, surface, layer, and elastic analyses: 184 match at the declared tolerance;
40 comparisons involving 1 K bulk references differ. The command reports both
matches and discrepancies; a successful command is not a claim that all cells
agree. The checked migration report is `provenance/workbook-audit.json`.

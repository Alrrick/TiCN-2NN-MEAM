# Check the Python results

The tests check that Python reads the files correctly and reproduces
the saved calculations. Follow the [Python setup](getting-started.md)
and run this command from the repository root with the environment active.

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Look for `OK` at the end. If a test fails, start with the file or value
named in its message. The tests read saved data and run small calculations.
Evaluating the physical model also requires comparison with experiments.

## Checks after code changes

Ruff checks formatting and common coding errors. Mypy checks data types. Install the extra tools before running these checks.

```bash
python -m pip install -c requirements-lock.txt -e '.[dev]'
ruff check .
ruff format --check .
mypy
```

## What the tests compare

| Check | Evidence |
| --- | --- |
| Original calculations | All 30 stability cases across 300 K, 1 K, and four surface datasets match the corrected source scripts. |
| Saved stability tables | Original-script calculations match all six supplied `Resultados.txt` tables exactly. |
| Layer positions | All eight TiC/TiN layers match the corrected source script's six reported quantities. |
| Workbook calculations | The tests check the values, cell addresses, source files and comparison results for all 224 entries in the [saved report](../provenance/workbook-audit.json). |
| Elastic evidence | Four properties for each of 14 saved runs and 20 workbook averages are compared. |
| Source integrity | The tests compare each public file in the inventory with its original SHA-256 checksum. |
| Potential consistency | All 35 case copies agree with both corrected root potential files. |
| LAMMPS inputs | Referenced structures and include/jump targets exist. Bulk temperature declarations match their dataset. |
| Log completeness | All 30 primary thermo logs parse completely and contain a final wall-time marker. |
| CLI behavior | Both bulk temperatures and surface-specific block counts work. The program checks that the selected case matches the folder. |
| Independent calculations | Hand-calculated means, sample SDs, rippling, surface energies, and translation invariance. |
| Malformed inputs | Synthetic truncated/empty logs, invalid values/species, geometry and sampling bounds. |

The expected values in `tests/legacy_reference.json` come from running
the original scripts in temporary folders. The process intercepted the
final `exit()` call and left the original inputs and workbook intact.
The `.py.txt` files preserve the scripts. The comparison results and file
checksums appear in `provenance/reference-generation.json`.

Use the [research data guide](research-data.md) to trace individual results
to the workbook. The tests repeat the analysis of saved files. GitHub runs
them and builds the Python package on Python 3.10 and 3.12.

## Check ignored files

```bash
git check-ignore 'Temp_Stab/A-Ti(C1.0,N0.0)/TiCN.anim'
git ls-files '*.anim' '**/lmp_mpi' '**/restart.equil'
```

The first command should identify the ignored local trajectory. The second should
print nothing. `.gitignore` affects new additions. It does not untrack files that
were already committed.

[All guides](README.md) · [Repository guide](../README.md)

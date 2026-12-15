# Check your Python results

I use these tests to check that Python reads the files correctly and
repeats the saved calculations. Follow the [README setup](../README.md)
and run this command from the repository root with the environment active.

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Look for `OK` at the end. If a test fails, start with the file or value
named in its message. The tests read saved data and run small calculations.
They cannot tell you whether the simulated material behaves like a real sample.

## If you change the code

I also check formatting, possible coding errors and how the code uses data
types. Install the extra tools before running these checks.

```bash
python -m pip install -c requirements-lock.txt -e '.[dev]'
ruff check .
ruff format --check .
mypy
```

## What I compare

| Check | Evidence |
| --- | --- |
| Original calculations | All 30 stability cases across 300 K, 1 K, and four surface datasets match the corrected source scripts. |
| Saved stability tables | Original-script calculations match all six supplied `Resultados.txt` tables exactly. |
| Layer positions | All eight TiC/TiN layers match the corrected source script's six reported quantities. |
| Workbook agreement | 184 of 224 comparisons match; 40 known 1 K reference discrepancies are explicitly recorded, not hidden. |
| Elastic evidence | Four properties for each of 14 saved runs and 20 workbook averages are compared. |
| Source integrity | Every public source file matches its migration-manifest hash; ignored files were separately verified locally before source deletion. |
| Potential consistency | All 35 case copies agree with both corrected root potential files. |
| LAMMPS inputs | Referenced structures and include/jump targets exist; bulk temperature declarations match their dataset. |
| Log completeness | All 30 primary thermo logs parse completely and contain a final wall-time marker. |
| CLI behavior | Both bulk temperatures and surface-specific block counts work; incompatible archive kind/temperature labels are rejected. |
| Independent calculations | Hand-calculated means, sample SDs, rippling, surface energies, and translation invariance. |
| Malformed inputs | Synthetic truncated/empty logs, invalid values/species, geometry and sampling bounds. |

I ran the original scripts in temporary folders to create the expected
values in `tests/legacy_reference.json`. I intercepted the final `exit()`
call and kept the original inputs and workbook intact. The files ending
in `.py.txt` preserve those scripts. I record the comparisons and file
checksums in `provenance/reference-generation.json`.

A passing test can confirm that the program found the same **40 differences**
in the workbook. Those cells contain 1 K bulk references. See the
[workbook comparison](archive-audit.md) before interpreting surface energies.
I used artificial examples of unfinished logs to test error handling because
all 30 saved logs are complete.

I checked the transfer of the files without launching new LAMMPS runs.
The tests cannot verify every spreadsheet formula or establish that each
simulation had settled. GitHub runs the checks and builds the package on
Python 3.10 and 3.12. The local transfer checks used Python 3.10 with the
versions in `requirements-lock.txt`.

## Check ignored files

```bash
git check-ignore 'Temp_Stab/A-Ti(C1.0,N0.0)/TiCN.anim'
git ls-files '*.anim' '**/lmp_mpi' '**/restart.equil'
```

The first command should identify the ignored local trajectory. The second should
print nothing. `.gitignore` affects new additions; it does not untrack files that
were already committed.

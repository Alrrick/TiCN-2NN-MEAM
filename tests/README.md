# Check the analysis against known results

The tests compare the analysis with both hand calculations and saved
results from the paper. After [setting up Python](../docs/getting-started.md), run
the tests from the repository root.

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Look for `OK` after the test list. The tests use saved data and run without LAMMPS.

| Test file | What the tests check |
| --- | --- |
| [test_core.py](test_core.py) | Log parsing, numerical examples, all six saved tables, 30 simulations and eight layers |
| [test_cli.py](test_cli.py) | Command options, reports and protection against overwriting input files |
| [test_migration.py](test_migration.py) | Original files, potential copies, LAMMPS inputs, log completion and workbook cells |

[legacy_reference.json](legacy_reference.json) contains the expected results.
The [file records](../provenance/README.md) trace them to the original scripts.
The [validation guide](../docs/validation.md) explains how to check code changes.

[Repository guide](../README.md)

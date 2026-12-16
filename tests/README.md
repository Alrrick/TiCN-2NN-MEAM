# Check the analysis against known results

I check the Python analysis in two ways. I use small examples that I can
solve by hand to check the arithmetic. I then compare the calculations
with the saved results from the paper.

You can run both sets of tests without installing LAMMPS. After
[setting up Python](../docs/getting-started.md), run this command from
the repository root.

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Look for `OK` at the end of the test list. If a test fails, use the file
name in the message to find the corresponding check below.

| Test file | What I check |
| --- | --- |
| [test_core.py](test_core.py) | Log parsing, numerical examples, all six saved tables, 30 simulations and eight layers |
| [test_cli.py](test_cli.py) | Command options, reports and protection against overwriting input files |
| [test_migration.py](test_migration.py) | Original files, potential copies, LAMMPS inputs, log completion and workbook cells |

I saved the expected results in [legacy_reference.json](legacy_reference.json).
The [file records](../provenance/README.md) document how I obtained them.
The [validation guide](../docs/validation.md) explains how to check code changes.

[Repository guide](../README.md)

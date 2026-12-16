# Check the analysis against known results

I use small examples with answers I can calculate by hand and saved data
from the paper. After [setting up Python](../docs/getting-started.md), run
the tests from the repository root.

```bash
MPLBACKEND=Agg python -m unittest discover -s tests -v
```

Look for `OK` after the test list. The tests read the saved data, so you
can run them without LAMMPS.

| Test file | What I check |
| --- | --- |
| [test_analysis.py](test_analysis.py) | Bulk results and incomplete logs |
| [test_core.py](test_core.py) | File formats, numerical examples, all 30 thermal and slab runs and eight layers |
| [test_cli.py](test_cli.py) | Command options, reports and protection against overwriting input files |
| [test_migration.py](test_migration.py) | Original files, potential copies, LAMMPS inputs, log completion and workbook cells |

I saved the expected results in [legacy_reference.json](legacy_reference.json).
The [file records](../provenance/README.md) document how I obtained them.
The [validation guide](../docs/validation.md) explains how to check code changes.

[Repository guide](../README.md)

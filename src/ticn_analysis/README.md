# How I analyze the simulation files

To follow a calculation, start with the [command you run](../../docs/python-package.md).
For example, `ticn-analyze bulk` reads tables from a LAMMPS log, selects
the rows you request, calculates a lattice parameter for each row and
saves the mean and spread in a JSON file.

| Step | Python files |
| --- | --- |
| Read command options | [cli.py](cli.py) and [__main__.py](__main__.py) |
| Read log tables and coordinates | [io.py](io.py) |
| Define the fields of each table and result | [models.py](models.py) |
| Calculate bulk statistics, rippling and surface energy | [analysis.py](analysis.py) |
| Select layer files and write the original text reports | [layers.py](layers.py) |
| Draw plots and record inputs, settings and versions | [reporting.py](reporting.py) |
| Recreate the sampling choices for each dataset | [cases.py](cases.py) and [legacy.py](legacy.py) |
| Compare calculations with saved Excel cells | [workbook.py](workbook.py) |

I kept the older histogram functions in [legacy_helpers.py](legacy_helpers.py).
For the supplied atomic coordinates, use the [layer command](../../docs/python-package.md#analyze-layer-exports).
See the [tests](../../tests/README.md) for small examples with known answers.

[Python source](../README.md) · [Repository guide](../../README.md)

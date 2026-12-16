# How I analyze the simulation files

I separated the calculations from the code that reads simulation files
and writes reports. You can use the table below to follow a result from
a [Python command](../../docs/python-package.md) to the function that
calculates it.

For example, `ticn-analyze bulk` reads the tables in a LAMMPS log and
selects the rows you specify. It calculates the lattice parameter for
each selected row, then saves the mean and standard deviation in a JSON file.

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

For the supplied atomic coordinates, use the [layer command](../../docs/python-package.md#analyze-layer-exports).
See the [tests](../../tests/README.md) for small examples with known answers.

[Python source](../README.md) · [Repository guide](../../README.md)

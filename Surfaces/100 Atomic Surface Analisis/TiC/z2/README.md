# TiC (100) · Layer z2

The files record the height of each Ti and C atom along the z axis.
Open [z2_400.dat](z2_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 2 for C) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiC' \
  --names z2 --start 400 --stop 451 --output runs/TiC-z2.json
```

The numbers identify files. The command stops before [z2_451.dat](z2_451.dat).
The script groups readings by atom type and takes the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 30.34434 | C9 |
| Mean for C | 30.35093 | C10 |
| Rippling | 0.00658 | C11 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiCresult.txt).
The calculation uses the full precision of both means before rounding.

[All TiC layers](../README.md) · [Repository guide](../../../../README.md)

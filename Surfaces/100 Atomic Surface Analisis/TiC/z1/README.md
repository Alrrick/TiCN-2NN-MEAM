# TiC (100) · Layer z1

The files record the height of each Ti and C atom along the z axis.
Open [z1_400.dat](z1_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 2 for C) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiC' \
  --names z1 --start 400 --stop 451 --output runs/TiC-z1.json
```

The numbers identify files. The command stops before [z1_451.dat](z1_451.dat).
The script groups readings by atom type and takes the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 32.52705 | C4 |
| Mean for C | 32.83311 | C5 |
| Rippling | 0.30606 | C6 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiCresult.txt).
The calculation uses the full precision of both means before rounding.

[All TiC layers](../README.md) · [Repository guide](../../../../README.md)

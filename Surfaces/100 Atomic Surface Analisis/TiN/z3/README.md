# TiN (100) · Layer z3

The files record the height of each Ti and N atom along the z axis.
Open [z3_400.dat](z3_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 3 for N) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiN' \
  --names z3 --start 400 --stop 451 --output runs/TiN-z3.json
```

The numbers identify files. The command stops before [z3_451.dat](z3_451.dat).
The script groups readings by atom type and takes the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 27.58015 | C37 |
| Mean for N | 27.58756 | C38 |
| Rippling | 0.00741 | C39 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiNresult.txt).
The calculation uses the full precision of both means before rounding.

[All TiN layers](../README.md) · [Repository guide](../../../../README.md)

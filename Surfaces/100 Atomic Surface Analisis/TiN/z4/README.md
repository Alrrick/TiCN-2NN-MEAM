# TiN (100) · Layer z4

The files record the height of each Ti and N atom along the z axis.
Open [z4_400.dat](z4_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 3 for N) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiN' \
  --names z4 --start 400 --stop 451 --output runs/TiN-z4.json
```

The numbers identify files. The command stops before [z4_451.dat](z4_451.dat).
The script groups readings by atom type and takes the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 25.46049 | C42 |
| Mean for N | 25.46176 | C43 |
| Rippling | 0.00126 | C44 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiNresult.txt).
The calculation uses the full precision of both means before rounding.

[All TiN layers](../README.md) · [Repository guide](../../../../README.md)

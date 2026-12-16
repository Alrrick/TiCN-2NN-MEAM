# TiN (100) · Layer z4

I used these coordinates to measure rippling in the fourth layer
of TiN (100). The mean heights of Ti and N in z4 differ by
**0.00126 Å** along the z axis.

You can inspect the individual atom heights in any of the `.dat` files.

Open [z4_400.dat](z4_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 3 for N) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiN' \
  --names z4 --start 400 --stop 451 --output runs/TiN-z4.json
```

The range refers to file numbers. The command stops before [z4_451.dat](z4_451.dat).
It groups the readings by atom type and calculates the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 25.46049 | C42 |
| Mean for N | 25.46176 | C43 |
| Rippling | 0.00126 | C44 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiNresult.txt).
I calculated rippling using the full precision of the two mean heights.
The table rounds the results for display.

[All TiN layers](../README.md) · [Repository guide](../../../../README.md)

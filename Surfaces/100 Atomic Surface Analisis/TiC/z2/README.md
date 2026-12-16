# TiC (100) · Layer z2

I used these coordinates to measure rippling in the second layer
of TiC (100). The mean heights of Ti and C in z2 differ by
**0.00658 Å** along the z axis.

You can inspect the individual atom heights in any of the `.dat` files.

Open [z2_400.dat](z2_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 2 for C) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiC' \
  --names z2 --start 400 --stop 451 --output runs/TiC-z2.json
```

The range refers to file numbers. The command stops before [z2_451.dat](z2_451.dat).
It groups the readings by atom type and calculates the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 30.34434 | C9 |
| Mean for C | 30.35093 | C10 |
| Rippling | 0.00658 | C11 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiCresult.txt).
I calculated rippling using the full precision of the two mean heights.
The table rounds the results for display.

[All TiC layers](../README.md) · [Repository guide](../../../../README.md)

# TiC (100) · Layer z3

I used these coordinates to measure rippling in the third layer
of TiC (100). The mean heights of Ti and C in z3 differ by
**0.01003 Å** along the z axis.

You can inspect the individual atom heights in any of the `.dat` files.

Open [z3_400.dat](z3_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 2 for C) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiC' \
  --names z3 --start 400 --stop 451 --output runs/TiC-z3.json
```

The range refers to file numbers. The command stops before [z3_451.dat](z3_451.dat).
It groups the readings by atom type and calculates the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 28.15478 | C14 |
| Mean for C | 28.16481 | C15 |
| Rippling | 0.01003 | C16 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiCresult.txt).
I calculated rippling using the full precision of the two mean heights.
The table rounds the results for display.

[All TiC layers](../README.md) · [Repository guide](../../../../README.md)

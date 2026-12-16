# TiN (100) · Layer z1

I used these coordinates to measure rippling in the outermost layer
of TiN (100). The mean heights of Ti and N in z1 differ by
**0.28044 Å** along the z axis.

You can inspect the individual atom heights in any of the `.dat` files.

Open [z1_400.dat](z1_400.dat) for an example. After two header lines,
the first column gives the atom type (1 for Ti, 3 for N) and the
second gives the height in ångströms (Å).

## Calculate rippling

First [set up Python](../../../../docs/getting-started.md). From the repository root, read files 400 through 450.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiN' \
  --names z1 --start 400 --stop 451 --output runs/TiN-z1.json
```

The range refers to file numbers. The command stops before [z1_451.dat](z1_451.dat).
It groups the readings by atom type and calculates the absolute difference
between the two mean heights.

| Quantity | Height (Å) | `SupAnalys` cell |
| --- | --- | --- |
| Mean for Ti | 31.72245 | C27 |
| Mean for N | 32.00289 | C28 |
| Rippling | 0.28044 | C29 |

Compare the report with the [workbook](../../../../Tablitas%20de%20datos_3.xlsx) or the [saved text report](../../TiNresult.txt).
I calculated rippling using the full precision of the two mean heights.
The table rounds the results for display.

[All TiN layers](../README.md) · [Repository guide](../../../../README.md)

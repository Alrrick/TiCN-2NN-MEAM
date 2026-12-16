# Heights of Ti and N atoms on TiN (100)

I measured the heights of Ti and N atoms in four layers near the
TiN (100) surface. For each layer, I calculated the mean height of each
element and the absolute difference between those means. We call this
difference **rippling**.

You can follow the layers from the surface (z1) into the crystal (z4).
Select a layer to open the coordinate files and repeat the calculation.

| Layer | Ti (Å) | N (Å) | Rippling (Å) | SupAnalys cells |
| --- | --- | --- | --- | --- |
| [z1](z1/README.md) | 31.72245 | 32.00289 | 0.28044 | C27:D29 |
| [z2](z2/README.md) | 29.68572 | 29.71987 | 0.03416 | C32:D34 |
| [z3](z3/README.md) | 27.58015 | 27.58756 | 0.00741 | C37:D39 |
| [z4](z4/README.md) | 25.46049 | 25.46176 | 0.00126 | C42:D44 |

In Table 8, we report the rippling in z1 and z2 as `r1` and `r2`.
For TiN, I obtained 0.28044 Å in z1 and 0.03416 Å in z2.
For calculations involving more than one layer, use the full precision
in the [saved report](../TiNresult.txt) or the [workbook](../../../Tablitas%20de%20datos_3.xlsx).

## Analyze all four layers

First [set up Python](../../../docs/getting-started.md). Run this command from the repository root.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiN' \
  --start 400 --stop 451 --output runs/TiN-layers.json
```

The report gives the mean and standard deviation for each group of atoms.
See the [Python guide](../../../docs/python-package.md#analyze-layer-exports)
for the file range and the units.

[TiC and TiN layers](../README.md) · [Repository guide](../../../README.md)

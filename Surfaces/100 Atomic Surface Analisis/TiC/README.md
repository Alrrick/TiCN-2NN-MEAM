# Heights of Ti and C atoms on TiC (100)

I measured the heights of Ti and C atoms in four layers near the
TiC (100) surface. For each layer, I calculated the mean height of each
element and the absolute difference between those means. We call this
difference **rippling**.

You can follow the layers from the surface (z1) into the crystal (z4).
Select a layer to open the coordinate files and repeat the calculation.

| Layer | Ti (Å) | C (Å) | Rippling (Å) | SupAnalys cells |
| --- | --- | --- | --- | --- |
| [z1](z1/README.md) | 32.52705 | 32.83311 | 0.30606 | C4:D6 |
| [z2](z2/README.md) | 30.34434 | 30.35093 | 0.00658 | C9:D11 |
| [z3](z3/README.md) | 28.15478 | 28.16481 | 0.01003 | C14:D16 |
| [z4](z4/README.md) | 25.98625 | 25.98707 | 0.00082 | C19:D21 |

In Table 8, we report the rippling in z1 and z2 as `r1` and `r2`.
For TiC, I obtained 0.30606 Å in z1 and 0.00658 Å in z2.
For calculations involving more than one layer, use the full precision
in the [saved report](../TiCresult.txt) or the [workbook](../../../Tablitas%20de%20datos_3.xlsx).

## Analyze all four layers

First [set up Python](../../../docs/getting-started.md). Run this command from the repository root.

```bash
ticn-analyze layers 'Surfaces/100 Atomic Surface Analisis/TiC' \
  --start 400 --stop 451 --output runs/TiC-layers.json
```

The report gives the mean and standard deviation for each group of atoms.
See the [Python guide](../../../docs/python-package.md#analyze-layer-exports)
for the file range and the units.

[TiC and TiN layers](../README.md) · [Repository guide](../../../README.md)

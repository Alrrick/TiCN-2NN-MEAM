# Heights of Ti and C atoms on TiC (100)

The table groups atoms by layer and type. Each row gives the two mean heights and
their absolute difference, or rippling, in ångströms (Å). Select a layer
to see the coordinate files and the command for that layer.

| Layer | Ti (Å) | C (Å) | Rippling (Å) | SupAnalys cells |
| --- | --- | --- | --- | --- |
| [z1](z1/README.md) | 32.52705 | 32.83311 | 0.30606 | C4:D6 |
| [z2](z2/README.md) | 30.34434 | 30.35093 | 0.00658 | C9:D11 |
| [z3](z3/README.md) | 28.15478 | 28.16481 | 0.01003 | C14:D16 |
| [z4](z4/README.md) | 25.98625 | 25.98707 | 0.00082 | C19:D21 |

For Table 8, compare z1 and z2 for the first two rippling values.
Use the full precision in the [saved report](../TiCresult.txt) or the
[workbook](../../../Tablitas%20de%20datos_3.xlsx) when calculating distances between layers.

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

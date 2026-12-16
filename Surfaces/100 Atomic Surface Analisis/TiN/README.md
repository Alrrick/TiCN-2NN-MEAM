# Heights of Ti and N atoms on TiN (100)

The table groups atoms by layer and type. Each row gives the two mean heights and
their absolute difference, or rippling, in ångströms (Å). Select a layer
to see the coordinate files and the command for that layer.

| Layer | Ti (Å) | N (Å) | Rippling (Å) | SupAnalys cells |
| --- | --- | --- | --- | --- |
| [z1](z1/README.md) | 31.72245 | 32.00289 | 0.28044 | C27:D29 |
| [z2](z2/README.md) | 29.68572 | 29.71987 | 0.03416 | C32:D34 |
| [z3](z3/README.md) | 27.58015 | 27.58756 | 0.00741 | C37:D39 |
| [z4](z4/README.md) | 25.46049 | 25.46176 | 0.00126 | C42:D44 |

For Table 8, compare z1 and z2 for the first two rippling values.
Use the full precision in the [saved report](../TiNresult.txt) or the
[workbook](../../../Tablitas%20de%20datos_3.xlsx) when calculating distances between layers.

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

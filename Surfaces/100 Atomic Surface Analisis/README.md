# Atomic layers at the (100) surface

I examined the surface in OVITO and exported the atom heights for four
layers in TiC and TiN. In Fig. 5, X represents C in TiC and N in TiN.
The difference between the mean heights of Ti and X within a single layer
is called **rippling**. Table 8 also compares distances between layers.

| Material | Coordinates and means | Saved results | Worksheet |
| --- | --- | --- | --- |
| TiC | [Layers z1–z4](TiC/README.md) | [TiCresult.txt](TiCresult.txt) | `SupAnalys` from C4 |
| TiN | [Layers z1–z4](TiN/README.md) | [TiNresult.txt](TiNresult.txt) | `SupAnalys` from C27 |

In the original reports, `capa` means layer and `ancho` gives the rippling
in ångströms (Å). I used the mean heights in the [workbook](../../Tablitas%20de%20datos_3.xlsx)
to calculate changes in layer spacing relative to the bulk crystal.

To repeat the calculation, choose a material above for the Python command.
To recreate the text reports with [the original method](analyze_surface_layers.py),
follow the [run guide](../../docs/reproduction.md#measure-surface-layer-rippling)
in a fresh folder. The script appends results each time it runs.

[Surface models](../README.md) · [Repository guide](../../README.md)

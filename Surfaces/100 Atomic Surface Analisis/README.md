# Rippling and layer spacing on TiC and TiN (100)

In Fig. 5, X stands for carbon in TiC and nitrogen in TiN. The researchers
examined the (100) surfaces by hand in OVITO and exported the heights of
Ti and X atoms in the first four layers. Table 8 reports two measurements
based on these heights.

- **Rippling** is the absolute difference between the mean heights of Ti
  and X in the same layer. For both TiC and TiN, the first layer rippled
  more than the second.
- **Layer spacing** measures the distance between atoms in different
  layers along the direction perpendicular to the surface. For TiC, the
  distance from carbon in layer 1 to titanium in layer 2 was 15.2% larger
  than the bulk spacing. [Follow the calculation in Excel](../../docs/research-data.md#measure-the-spacing-between-two-layers).

| Material | Coordinates and means | Saved results | Worksheet |
| --- | --- | --- | --- |
| TiC | [Layers z1–z4](TiC/README.md) | [TiCresult.txt](TiCresult.txt) | `SupAnalys` from C4 |
| TiN | [Layers z1–z4](TiN/README.md) | [TiNresult.txt](TiNresult.txt) | `SupAnalys` from C27 |

In the original reports, `capa` means layer and `ancho` gives the rippling
in ångströms (Å). The [workbook](../../Tablitas%20de%20datos_3.xlsx)
uses the mean heights to calculate changes in layer spacing relative to the bulk crystal.

To repeat the calculation, choose a material above for the Python command.
To recreate the text reports with [the original method](analyze_surface_layers.py),
follow the [run guide](../../docs/reproduction.md#measure-surface-layer-rippling)
in a fresh folder. The script appends results each time it runs.

[Surface models](../README.md) · [Repository guide](../../README.md)

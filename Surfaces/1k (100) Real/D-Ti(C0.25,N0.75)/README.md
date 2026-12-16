# D · TiC₀.₂₅N₀.₇₅ on (100)

The model uses a slab of **4,096 atoms** for this (100) surface (nominal `x = 0.25`).
The simulation heats the slab from 1 to 50 K, cools it to 1 K and holds it there for 5 ps.

In the [workbook](../../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`. F24 and F25 hold
the total slab energies before and after relaxation. C24 gives the bulk
reference per atom. The calculation uses the area in J25 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M25 | 1.808 |
| Unrelaxed | M24 | 5.818 |

The researchers inspected the slab by hand in OVITO. The [worked example](../../../docs/research-data.md#follow-one-surface-result)
shows how the workbook converts total energies to energy per unit area.

## Read or repeat this run

- The [simulation log](temp_v1.log) supplies the readings for the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads [Ti(C0.25,N0.75)_surf_v1.data](Ti%28C0.25%2CN0.75%29_surf_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[(100) slabs](../README.md) · [Repository guide](../../../README.md)

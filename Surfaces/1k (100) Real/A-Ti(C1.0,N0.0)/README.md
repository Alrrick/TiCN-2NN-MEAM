# A · TiC on (100)

I used a slab of **4,096 atoms** for this (100) surface (nominal `x = 1`).
I heated it from 1 to 50 K, cooled it back to 1 K and held it there for 5 ps.

In the [workbook](../../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`. F15 and F16 hold
the total slab energies before and after relaxation. C15 gives the bulk
reference per atom. I used the area in J16 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M16 | 3.100 |
| Unrelaxed | M15 | 3.329 |

I used OVITO to examine the slab by hand. The [worked example](../../../docs/research-data.md#follow-one-surface-result)
shows how I converted the total energies to energy per unit area.

## Read or repeat this run

- [Simulation log](temp_v1.log) contains the readings I used for the [five-composition analysis](../README.md).
- [LAMMPS instructions](temp_code.inp) read [Ti(C1.0,N0.0)_surf_v1.data](Ti%28C1.0%2CN0.0%29_surf_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[(100) slabs](../README.md) · [Repository guide](../../../README.md)

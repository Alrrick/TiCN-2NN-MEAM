# E · TiN on (111) Ti

I used a slab of **4,872 atoms** for this (111) Ti surface (nominal `x = 0`).
I heated it from 1 to 50 K, cooled it back to 1 K and held it there for 5 ps.

In the [workbook](../../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`. F69 and F70 hold
the total slab energies before and after relaxation. C69 gives the bulk
reference per atom. I used the area in J70 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M70 | 2.204 |
| Unrelaxed | M69 | 2.634 |

I used OVITO to examine the slab by hand. The [worked example](../../../docs/research-data.md#follow-one-surface-result)
shows how I converted the total energies to energy per unit area.

## Read or repeat this run

- [Simulation log](temp_v1.log) contains the readings I used for the [five-composition analysis](../README.md).
- [LAMMPS instructions](temp_code.inp) read [Ti(C0.0,N1.0)_surfTi111_v1.data](Ti%28C0.0%2CN1.0%29_surfTi111_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[(111) Ti slabs](../README.md) · [Repository guide](../../../README.md)

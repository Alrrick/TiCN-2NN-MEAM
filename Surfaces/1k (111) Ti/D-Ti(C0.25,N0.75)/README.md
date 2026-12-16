# D · TiC₀.₂₅N₀.₇₅ on (111) Ti

I used a slab of **4,872 atoms** for this (111) Ti surface (nominal `x = 0.25`).
I heated it from 1 to 50 K, cooled it back to 1 K and held it there for 5 ps.

In the [workbook](../../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`. F66 and F67 hold
the total slab energies before and after relaxation. C66 gives the bulk
reference per atom. I used the area in J67 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M67 | 2.786 |
| Unrelaxed | M66 | 7.495 |

I used OVITO to examine the slab by hand. The [worked example](../../../docs/research-data.md#follow-one-surface-result)
shows how I converted the total energies to energy per unit area.

## Read or repeat this run

- [Simulation log](temp_v1.log) contains the readings I used for the [five-composition analysis](../README.md).
- [LAMMPS instructions](temp_code.inp) read [Ti(C0.25,N0.75)_surfTi111_v1.data](Ti%28C0.25%2CN0.75%29_surfTi111_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[(111) Ti slabs](../README.md) · [Repository guide](../../../README.md)

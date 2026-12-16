# B · TiC₀.₇₅N₀.₂₅ on (110)

I used a slab of **4,608 atoms** for this (110) surface (nominal `x = 0.75`).
I heated it from 1 to 50 K, cooled it back to 1 K and held it there for 5 ps.

In the [workbook](../../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`. F39 and F40 hold
the total slab energies before and after relaxation. C39 gives the bulk
reference per atom. I used the area in J40 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M40 | 3.709 |
| Unrelaxed | M39 | 7.874 |

I used OVITO to examine the slab by hand. The [worked example](../../../docs/research-data.md#follow-one-surface-result)
shows how I converted the total energies to energy per unit area.

## Read or repeat this run

- [Simulation log](temp_v1.log) contains the readings I used for the [five-composition analysis](../README.md).
- [LAMMPS instructions](temp_code.inp) read [Ti(C0.75,N0.25)_surf110_v1.data](Ti%28C0.75%2CN0.25%29_surf110_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[(110) slabs](../README.md) · [Repository guide](../../../README.md)

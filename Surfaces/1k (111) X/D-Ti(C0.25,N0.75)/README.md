# D · TiC₀.₂₅N₀.₇₅ on (111) X

The model uses a slab of **4,872 atoms** for this (111) X surface (nominal `x = 0.25`).
The simulation heats the slab from 1 to 50 K, cools it to 1 K and holds it there for 5 ps.

In the [workbook](../../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`. F87 and F88 hold
the total slab energies before and after relaxation. C87 gives the bulk
reference per atom. The calculation uses the area in J88 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M88 | 4.350 |
| Unrelaxed | M87 | 8.247 |

The researchers inspected the slab by hand in OVITO. The [worked example](../../../docs/research-data.md#follow-one-surface-result)
shows how the workbook converts total energies to energy per unit area.

## Read or repeat this run

- The [simulation log](temp_v1.log) supplies the readings for the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads [Ti(C0.25,N0.75)_surfX111_v1.data](Ti%28C0.25%2CN0.75%29_surfX111_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[(111) X slabs](../README.md) · [Repository guide](../../../README.md)

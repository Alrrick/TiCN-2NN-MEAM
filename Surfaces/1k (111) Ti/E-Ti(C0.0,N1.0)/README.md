# E · TiN on (111) Ti

The model uses a slab of **4,872 atoms** for this (111) Ti surface (nominal `x = 0`).
The simulation heats the slab from 1 to 50 K, cools it to 1 K and holds it there for 5 ps.

In the [workbook](../../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`. F69 and F70 hold
the total slab energies before and after relaxation. C69 gives the bulk
reference per atom. The calculation uses the area in J70 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M70 | 2.204 |
| Unrelaxed | M69 | 2.634 |

The researchers inspected the slab by hand in OVITO. The [worked example](../../../docs/research-data.md#follow-one-surface-result)
shows how the workbook converts total energies to energy per unit area.

## Read or repeat this run

- The [simulation log](temp_v1.log) supplies the readings for the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads [Ti(C0.0,N1.0)_surfTi111_v1.data](Ti%28C0.0%2CN1.0%29_surfTi111_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[(111) Ti slabs](../README.md) · [Repository guide](../../../README.md)

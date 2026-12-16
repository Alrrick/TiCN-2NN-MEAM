# A · TiC on (110)

We used a slab of **4,608 atoms** to calculate the surface energy of
TiC (nominal `x = 1`). The slab exposes the (110) face.

We heated the slab from 1 to 50 K, cooled it back to 1 K and held it
there for 5 ps. You can compare the energies before and after relaxation
in Table 7.

To trace my calculation in the [workbook](../../../Tablitas%20de%20datos_3.xlsx),
open `Energias Superficiales`. F36 and F37 hold
the total slab energies before and after relaxation. C36 gives the bulk
reference per atom. I used the area in J37 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M37 | 4.066 |
| Unrelaxed | M36 | 4.209 |

I examined the slab by hand in OVITO. In the [worked example](../../../docs/research-data.md#follow-one-surface-result),
I show how to calculate the energy per unit area from the slab energy,
bulk reference and area of one face.

## Read or repeat this run

- Open the [simulation log](temp_v1.log) to see the readings I used in the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads the starting structure from [Ti(C1.0,N0.0)_surf110_v1.data](Ti%28C1.0%2CN0.0%29_surf110_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat the simulation, copy the input, structure and both potential
files into a new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using this case’s files.
Run `lmp -in temp_code.inp` in the new folder to create `temp_v1.log`
and `TiCN.anim` without overwriting the saved log.

[(110) slabs](../README.md) · [Repository guide](../../../README.md)

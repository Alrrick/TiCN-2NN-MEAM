# D · TiC₀.₂₅N₀.₇₅ on (111) X

We used a slab of **4,872 atoms** to calculate the surface energy of
TiC₀.₂₅N₀.₇₅ (nominal `x = 0.25`). The slab exposes the (111) face with carbon and nitrogen in the outer layer.

We heated the slab from 1 to 50 K, cooled it back to 1 K and held it
there for 5 ps. You can compare the energies before and after relaxation
in Table 7.

To trace my calculation in the [workbook](../../../Tablitas%20de%20datos_3.xlsx),
open `Energias Superficiales`. F87 and F88 hold
the total slab energies before and after relaxation. C87 gives the bulk
reference per atom. I used the area in J88 for the relaxed surface.

| Table 7 | Cell | Surface energy (J/m²) |
| --- | --- | --- |
| Relaxed | M88 | 4.350 |
| Unrelaxed | M87 | 8.247 |

I examined the slab by hand in OVITO. In the [worked example](../../../docs/research-data.md#follow-one-surface-result),
I show how to calculate the energy per unit area from the slab energy,
bulk reference and area of one face.

## Read or repeat this run

- Open the [simulation log](temp_v1.log) to see the readings I used in the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads the starting structure from [Ti(C0.25,N0.75)_surfX111_v1.data](Ti%28C0.25%2CN0.75%29_surfX111_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat the simulation, copy the input, structure and both potential
files into a new folder. Follow the [run guide](../../../docs/reproduction.md#run-and-analyze-a-surface-case) using this case’s files.
Run `lmp -in temp_code.inp` in the new folder to create `temp_v1.log`
and `TiCN.anim` without overwriting the saved log.

[(111) X slabs](../README.md) · [Repository guide](../../../README.md)

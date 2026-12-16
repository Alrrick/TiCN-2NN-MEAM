# D · TiC₀.₂₅N₀.₇₅ in bulk at 1 K

I modeled the cubic B1 structure with 4,096 atoms.
The archived input targets 1 K and 0 bar.
The crystal contains 2,048 Ti, 512 C and 1,536 N atoms (`x = 0.25`). Its 512 cubic cells fill the box.

The [saved analysis](../Resultados.txt) gives a mean lattice parameter of **4.26097 Å**
and a total potential energy of **-27335.696 eV**. To find the bulk entries
in the [workbook](../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`, C7:F7.
For the surface calculations in Section 4.3, I recorded the bulk reference
for each slab in column C of the corresponding surface block.

Compare the same composition at [300 K](../../Temp_Stab/D-Ti%28C0.25%2CN0.75%29/README.md).

## Read or repeat this run

- [Simulation log](temp_v1.log) contains the readings I used for the [five-composition analysis](../README.md).
- [LAMMPS instructions](temp_code.inp) read [Ti(C0.25,N0.75)_v1.data](Ti%28C0.25%2CN0.75%29_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../docs/reproduction.md#run-a-bulk-tic-simulation-at-300-k) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[Bulk at 1 K](../README.md) · [Repository guide](../../README.md)

# E · TiN in bulk at 1 K

The simulation box contains 512 cubic B1 cells with 4,096 atoms in total.
The composition is 2,048 Ti, 0 C and 2,048 N atoms (`x = 0`).
The archived input targets 1 K and 0 bar.

The [saved analysis](../Resultados.txt) gives a mean lattice parameter of **4.23383 Å**
and a total potential energy of **-27094.511 eV**. To find the bulk entries
in the [workbook](../../Tablitas%20de%20datos_3.xlsx), open `Energias Superficiales`, C8:F8.
For the surface calculations in Section 4.3, column C of each slab’s table
lists the bulk reference energy per atom.

Compare the same composition at [300 K](../../Temp_Stab/E-Ti%28C0.0%2CN1.0%29/README.md).

## Read or repeat this run

- The [simulation log](temp_v1.log) supplies the readings for the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads [Ti(C0.0,N1.0)_v1.data](Ti%28C0.0%2CN1.0%29_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../docs/reproduction.md#run-a-bulk-tic-simulation-at-300-k) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[Bulk at 1 K](../README.md) · [Repository guide](../../README.md)

# B · TiC₀.₇₅N₀.₂₅ in bulk at 1 K

We simulated TiC₀.₇₅N₀.₂₅ (`x = 0.75`) to compare the crystal interior with the slabs in Section 4.3.
We used 512 cubic B1 cells with 4,096 atoms in total. The starting
structure contains 2,048 Ti, 1,536 C and 512 N atoms. The archived LAMMPS input
targets 1 K and 0 bar.

My [analysis of the saved log](../Resultados.txt) gives a mean lattice parameter of **4.30056 Å**
and a total potential energy of **-27898.364 eV**. You can find the bulk entries
in the [workbook](../../Tablitas%20de%20datos_3.xlsx) under `Energias Superficiales`, C5:F5.
To follow the surface energy calculation, use the bulk reference I recorded
in column C of the table for each slab.

Compare the same composition at [300 K](../../Temp_Stab/B-Ti%28C0.75%2CN0.25%29/README.md).

## Read or repeat this run

- Open the [simulation log](temp_v1.log) to see the readings I used in the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads the starting structure from [Ti(C0.75,N0.25)_v1.data](Ti%28C0.75%2CN0.25%29_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat the simulation, copy the input, structure and both potential
files into a new folder. Follow the [run guide](../../docs/reproduction.md#run-a-bulk-tic-simulation-at-300-k) using this case’s files.
Run `lmp -in temp_code.inp` in the new folder to create `temp_v1.log`
and `TiCN.anim` without overwriting the saved log.

[Bulk at 1 K](../README.md) · [Repository guide](../../README.md)

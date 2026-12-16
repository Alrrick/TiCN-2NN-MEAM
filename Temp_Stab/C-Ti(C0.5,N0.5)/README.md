# C · TiC₀.₅N₀.₅ in bulk at 300 K

We simulated TiC₀.₅N₀.₅ (`x = 0.5`) to calculate the lattice parameter and formation enthalpy reported in Table 5.
We used 512 cubic B1 cells with 4,096 atoms in total. The starting
structure contains 2,048 Ti, 1,024 C and 1,024 N atoms. The archived LAMMPS input
targets 300 K and 0 bar.

My [analysis of the saved log](../Resultados.txt) gives a mean lattice parameter of **4.28949 Å**
and a total potential energy of **-27467.081 eV**. You can find the bulk entries
in the [workbook](../../Tablitas%20de%20datos_3.xlsx) under `bulk a 300k`, P6:S6.
I used the atom counts in C19:E19 and the elemental energies in D3:D5
to calculate the formation enthalpy of **-1.286 eV per atom** in I19.
You can compare this composition with the other four in Fig. 2 (lattice
parameter) and Fig. 3 (formation enthalpy).

Compare the same composition at [1 K](../../Temp_Stab_1K/C-Ti%28C0.5%2CN0.5%29/README.md).

## Read or repeat this run

- Open the [simulation log](temp_v1.log) to see the readings I used in the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads the starting structure from [Ti(C0.5,N0.5)_v1.data](Ti%28C0.5%2CN0.5%29_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat the simulation, copy the input, structure and both potential
files into a new folder. Follow the [run guide](../../docs/reproduction.md#run-a-bulk-tic-simulation-at-300-k) using this case’s files.
Run `lmp -in temp_code.inp` in the new folder to create `temp_v1.log`
and `TiCN.anim` without overwriting the saved log.

[Bulk at 300 K](../README.md) · [Repository guide](../../README.md)

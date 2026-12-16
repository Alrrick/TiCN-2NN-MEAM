# E · TiN in bulk at 300 K

We simulated TiN (`x = 0`) to calculate the lattice parameter and formation enthalpy reported in Table 5.
We used 512 cubic B1 cells with 4,096 atoms in total. The starting
structure contains 2,048 Ti, 0 C and 2,048 N atoms. The archived LAMMPS input
targets 300 K and 0 bar.

My [analysis of the saved log](../Resultados.txt) gives a mean lattice parameter of **4.24400 Å**
and a total potential energy of **-26931.360 eV**. You can find the bulk entries
in the [workbook](../../Tablitas%20de%20datos_3.xlsx) under `bulk a 300k`, P8:S8.
I used the atom counts in C31:E31 and the elemental energies in D3:D5
to calculate the formation enthalpy of **-1.779 eV per atom** in I31.
You can compare this composition with the other four in Fig. 2 (lattice
parameter) and Fig. 3 (formation enthalpy).

Compare the same composition at [1 K](../../Temp_Stab_1K/E-Ti%28C0.0%2CN1.0%29/README.md).

## Read or repeat this run

- Open the [simulation log](temp_v1.log) to see the readings I used in the [five-composition analysis](../README.md).
- The [LAMMPS input](temp_code.inp) reads the starting structure from [Ti(C0.0,N1.0)_v1.data](Ti%28C0.0%2CN1.0%29_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat the simulation, copy the input, structure and both potential
files into a new folder. Follow the [run guide](../../docs/reproduction.md#run-a-bulk-tic-simulation-at-300-k) using this case’s files.
Run `lmp -in temp_code.inp` in the new folder to create `temp_v1.log`
and `TiCN.anim` without overwriting the saved log.

[Bulk at 300 K](../README.md) · [Repository guide](../../README.md)

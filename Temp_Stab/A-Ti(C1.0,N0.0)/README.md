# A · TiC in bulk at 300 K

I modeled the cubic B1 structure with 4,096 atoms.
The archived input targets 300 K and 0 bar.
The crystal contains 2,048 Ti, 2,048 C and 0 N atoms (`x = 1`). Its 512 cubic cells fill the box.

The [saved analysis](../Resultados.txt) gives a mean lattice parameter of **4.32617 Å**
and a total potential energy of **-28096.709 eV**. To find the bulk entries
in the [workbook](../../Tablitas%20de%20datos_3.xlsx), open `bulk a 300k`, P4:S4.
I used the atom counts in C9:E9 and the elemental energies in D3:D5
to calculate the formation enthalpy of **-0.816 eV per atom** in I9.
Table 5 lists the lattice parameter (Fig. 2) and formation enthalpy (Fig. 3).

Compare the same composition at [1 K](../../Temp_Stab_1K/A-Ti%28C1.0%2CN0.0%29/README.md).

## Read or repeat this run

- [Simulation log](temp_v1.log) contains the readings I used for the [five-composition analysis](../README.md).
- [LAMMPS instructions](temp_code.inp) read [Ti(C1.0,N0.0)_v1.data](Ti%28C1.0%2CN0.0%29_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../docs/reproduction.md#run-a-bulk-tic-simulation-at-300-k) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[Bulk at 300 K](../README.md) · [Repository guide](../../README.md)

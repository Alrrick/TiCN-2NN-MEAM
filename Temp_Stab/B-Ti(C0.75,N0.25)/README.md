# B · TiC₀.₇₅N₀.₂₅ in bulk at 300 K

I modeled the cubic B1 structure with 4,096 atoms.
The archived input targets 300 K and 0 bar.
The crystal contains 2,048 Ti, 1,536 C and 512 N atoms (`x = 0.75`). Its 512 cubic cells fill the box.

The [saved analysis](../Resultados.txt) gives a mean lattice parameter of **4.30762 Å**
and a total potential energy of **-27735.647 eV**. To find the bulk entries
in the [workbook](../../Tablitas%20de%20datos_3.xlsx), open `bulk a 300k`, P5:S5.
I used the atom counts in C13:E13 and the elemental energies in D3:D5
to calculate the formation enthalpy of **-1.040 eV per atom** in I13.
Table 5 lists the lattice parameter (Fig. 2) and formation enthalpy (Fig. 3).

Compare the same composition at [1 K](../../Temp_Stab_1K/B-Ti%28C0.75%2CN0.25%29/README.md).

## Read or repeat this run

- [Simulation log](temp_v1.log) contains the readings I used for the [five-composition analysis](../README.md).
- [LAMMPS instructions](temp_code.inp) read [Ti(C0.75,N0.25)_v1.data](Ti%28C0.75%2CN0.25%29_v1.data).
- [TiCN.meam](TiCN.meam) and [library.meam](library.meam) define how the atoms interact.

To repeat this run, copy the input, structure and both potential files into a
new folder. Follow the [run guide](../../docs/reproduction.md#run-a-bulk-tic-simulation-at-300-k) using the files above. In that copy,
run `lmp -in temp_code.inp`. LAMMPS writes `temp_v1.log` and `TiCN.anim`.

[Bulk at 300 K](../README.md) · [Repository guide](../../README.md)

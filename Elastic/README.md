# Elastic constants and bulk modulus

I calculated the values in Table 6 and Fig. 4 by stretching and shearing
a crystal slightly, relaxing the atoms and measuring the change in stress.
I used energy minimization for these calculations. The separate bulk runs
at [1 K](../Temp_Stab_1K/README.md) and [300 K](../Temp_Stab/README.md)
track how the crystal behaves at a set temperature.

| Case | x | Saved runs | Mean bulk modulus (GPa) | Excel cell |
| --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | 1 | 258.996 | J5 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | 4 | 249.953 | J10 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | 4 | 257.037 | J15 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | 4 | 272.750 | J20 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | 1 | 294.994 | J25 |

## Read the results

Open `Datos Elásticos` in the [workbook](../Tablitas%20de%20datos_3.xlsx). Each group of four rows
starts with the bulk modulus B, a measure of resistance to compression.
The next three rows give the elastic constants C11, C12 and C44. For cubic
crystals, `B = (C11 + 2 × C12) / 3`. I used columns D–G for individual
runs in gigapascals (GPa). Column J gives their average in units of
10¹² dyn/cm². One of those units equals 100 GPa.

[Follow the TiC example](../docs/research-data.md#follow-one-elastic-result)
to convert the value at the end of the log to the value in the paper.

## Repeat a calculation

I adapted Aidan Thompson’s LAMMPS example. Each input applies positive and
negative strains in six directions, starting with a strain of `10⁻⁶`.
Select a case above for the input files and logs, then follow the
[run guide](../docs/reproduction.md#measure-elastic-stiffness) in a working copy.

[Repository guide](../README.md)

# Elastic constants and bulk modulus of cubic TiCₓN₁₋ₓ

I tested how well the potential describes the crystal’s response to
compression and shear. For each composition, I stretched or sheared the
crystal slightly, relaxed the atoms and calculated the change in stress.
These calculations use energy minimization. I ran the [1 K](../Temp_Stab_1K/README.md)
and [300 K](../Temp_Stab/README.md) bulk simulations separately.

Table 6 compares the elastic constants and bulk modulus with published
experiments and first-principles calculations. Fig. 4 shows the bulk
modulus alone. For TiC I obtained **259 GPa** after rounding. Table 6
lists the same value for the experiment cited as reference 46.

| Case | x | Saved runs | B (GPa) | C11 (GPa) | C12 (GPa) | C44 (GPa) | Cells |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | 1 | 258.996 | 533.459 | 121.765 | 165.178 | J5:J8 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | 4 | 249.953 | 505.611 | 122.107 | 149.698 | J10:J13 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | 4 | 257.037 | 509.351 | 130.832 | 163.236 | J15:J18 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | 4 | 272.750 | 537.104 | 140.537 | 180.329 | J20:J23 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | 1 | 294.994 | 579.816 | 152.584 | 188.253 | J25:J28 |

## Read the results

The table above gives the mean values in gigapascals (GPa). For the values
in the units of Table 6, open `Datos Elásticos` in the [workbook](../Tablitas%20de%20datos_3.xlsx). Each group of four rows
starts with the bulk modulus B, a measure of resistance to compression.
The next three rows give the elastic constants C11, C12 and C44. For cubic
crystals, `B = (C11 + 2 × C12) / 3`. I used columns D–G for individual
runs in GPa. Column J gives their average in units of
10¹² dyn/cm². One of those units equals 100 GPa.

[Follow the TiC example](../docs/research-data.md#follow-one-elastic-result)
to convert the value at the end of the log to the value in the paper.

## Repeat a calculation

I adapted Aidan Thompson’s LAMMPS example. Each input applies positive and
negative strains in six directions, starting with a strain of `10⁻⁶`.
Select a case above for the input files and logs, then follow the
[run guide](../docs/reproduction.md#measure-elastic-stiffness) in a working copy.

[Repository guide](../README.md)

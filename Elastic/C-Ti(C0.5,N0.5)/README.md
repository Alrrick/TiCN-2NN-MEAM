# Elastic properties of C · TiC₀.₅N₀.₅

This calculation gives the stiffness of the cubic B1 crystal at `x = 0.5`.
The bulk modulus is **257.037 GPa**, or **2.570** in the units of Table 6.
The three elastic constants are C11 = 509.351 GPa, C12 = 130.832 GPa
and C44 = 163.236 GPa.

| Input | Settings | Atoms | Saved output | Bulk modulus (GPa) |
| --- | --- | --- | --- | --- |
| [v1](in_v1.elastic) | [init_v1.mod](init_v1.mod) | [Structure](Ti%28C0.5%2CN0.5%29_v1.data) | [v1 log](Ti%28C0.5%2CN0.5%29_v1.log) | 257.286 |
| [v2](in_v2.elastic) | [init_v2.mod](init_v2.mod) | [Structure](Ti%28C0.5%2CN0.5%29_v2.data) | [v2 log](Ti%28C0.5%2CN0.5%29_v2.log) | 256.676 |
| [v3](in_v3.elastic) | [init_v3.mod](init_v3.mod) | [Structure](Ti%28C0.5%2CN0.5%29_v3.data) | [v3 log](Ti%28C0.5%2CN0.5%29_v3.log) | 256.364 |
| [v4](in_v4.elastic) | [init_v4.mod](init_v4.mod) | [Structure](Ti%28C0.5%2CN0.5%29_v4.data) | [v4 log](Ti%28C0.5%2CN0.5%29_v4.log) | 257.821 |

In `Datos Elásticos` in the [workbook](../../Tablitas%20de%20datos_3.xlsx), rows 15–18 give the bulk
modulus, C11, C12 and C44 in that order. Columns D–G correspond to v1–v4.
Column J gives the mean of the saved values in each row divided by 100.
See J15 for the bulk modulus in Fig. 4.

## Run one version

Copy the `.elastic`, `.mod`, `.data` and `.meam` files into a new folder.
Check [potential.mod](potential.mod) for the pair style and [displace.mod](displace.mod)
for the applied strains. From the copy, run `lmp -in in_v1.elastic` for v1.
Search the end of the log for `Bulk Modulus` and `Elastic Constant`.

Follow the [elastic run guide](../../docs/reproduction.md#measure-elastic-stiffness)
for other versions. Run them separately because they share `restart.equil`.

[Elastic simulations](../README.md) · [Repository guide](../../README.md)

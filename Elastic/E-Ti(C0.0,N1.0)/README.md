# Elastic properties of E · TiN

We calculated how cubic TiN (`x = 0`) responds to small changes in
volume and shape. You can use the input files and logs for case E to
trace the results for this B1 crystal to Table 6 and Fig. 4.

The bulk modulus is **294.994 GPa**, or **2.950** in the units of Table 6.
The three elastic constants are C11 = 579.816 GPa, C12 = 152.584 GPa
and C44 = 188.253 GPa.

| Input | Settings | Atoms | Saved output | Bulk modulus (GPa) |
| --- | --- | --- | --- | --- |
| [v1](in_v1.elastic) | [init_v1.mod](init_v1.mod) | [Structure](Ti%28C0.0%2CN1.0%29_v1.data) | [v1 log](Ti%28C0.0%2CN1.0%29_v1.log) | 294.994 |
| [v2](in_v2.elastic) | [init_v2.mod](init_v2.mod) | [Structure](Ti%28C0.0%2CN1.0%29_v2.data) | — | — |
| [v3](in_v3.elastic) | [init_v3.mod](init_v3.mod) | [Structure](Ti%28C0.0%2CN1.0%29_v3.data) | — | — |
| [v4](in_v4.elastic) | [init_v4.mod](init_v4.mod) | [Structure](Ti%28C0.0%2CN1.0%29_v4.data) | — | — |

You can find the results in `Datos Elásticos` in the [workbook](../../Tablitas%20de%20datos_3.xlsx).
Rows 25–28 give the bulk modulus, C11, C12 and C44, in that order.
Columns D–G correspond to v1–v4.

For this composition, I used the v1 results in column D. I divided each
value in GPa by 100 to obtain the values in column J in the units of Table 6. Cell J25 gives the bulk modulus plotted in Fig. 4.

## Run one version

Copy the `.elastic`, `.mod`, `.data` and `.meam` files into a new folder.
Check [potential.mod](potential.mod) for the pair style and [displace.mod](displace.mod)
for the applied strains. From the copy, run `lmp -in in_v1.elastic` for v1.
Search the end of the log for `Bulk Modulus` and `Elastic Constant`.

Follow the [elastic run guide](../../docs/reproduction.md#measure-elastic-stiffness)
for other versions. Run them separately because they share `restart.equil`.

[Elastic simulations](../README.md) · [Repository guide](../../README.md)

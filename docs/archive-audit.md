# Trace my results from the simulations to the workbook

I keep the final calculations in [my research workbook](../Tablitas%20de%20datos_3.xlsx).
Use the worksheet names below to follow a result back to the simulation files.
In each folder, A through E run from pure TiC to pure TiN.

| What I studied | Where to find the data | Where to look in Excel |
| --- | --- | --- |
| Crystal size and energy at 300 K | [Bulk logs and results](../Temp_Stab/) | `bulk a 300k`, P4:S8 |
| Bulk crystal at 1 K | [Low-temperature runs](../Temp_Stab_1K/) | `Energias Superficiales`, C4:F8 holds the bulk values recorded for the surface study |
| Resistance to compression and shear | [Elastic simulations](../Elastic/) | `Datos Elásticos`, columns D–G for individual runs and J for averages divided by 100 |
| Energy of exposed crystal faces | [Slab simulations](../Surfaces/) | `Energias Superficiales`, columns C, F, J, L and M |
| Heights of Ti and C or N atoms | [Layer coordinates](../Surfaces/100%20Atomic%20Surface%20Analisis/) | `SupAnalys` |

## Follow one elastic result

I calculated the bulk modulus from the [TiC elastic log](../Elastic/A-Ti%28C1.0%2CN0.0%29/Ti%28C1.0%2CN0.0%29_v1.log).
Search for `Bulk Modulus =` near the end. The value is about 259 GPa.
Cell D5 of `Datos Elásticos` gives the value in GPa. Cell J5 divides the
average by 100, giving 2.59 in the units I used in Table 6 of the paper.

## Follow one surface result

Atoms at a surface have fewer neighbours than atoms inside the crystal.
They can shift as the surface relaxes. I used OVITO to examine the surface
by hand and Excel to calculate the energy per unit area.

For the relaxed TiC (100) surface, open `Energias Superficiales` and follow
row 16. The [TiC slab log](../Surfaces/1k%20%28100%29%20Real/A-Ti%28C1.0%2CN0.0%29/temp_v1.log)
contains the energy readings.

1. Find the total slab energy in F16. Multiply the bulk energy per atom in C15 by the atom count in C13.
2. Subtract that bulk energy from F16. This gives the excess energy of the slab.
3. Multiply the lengths in H16 and I16 to get the area of one face in J16.
4. Divide the excess energy by twice that area. L16 gives the result in eV/Å².
5. M16 applies the workbook’s conversion factor, `4.155/0.259`. The result rounds to **3.100 J/m²**, as in Table 7.

For the published calculation, use the references recorded in the workbook.
For a new study, choose a bulk reference for your composition and temperature
and record the value with the slab energy. The [run guide](reproduction.md)
explains the geometry and the Python calculation.

## Check the source files

I share the [cell-by-cell comparison](../provenance/workbook-audit.json)
so you can inspect all 224 checks. Each record gives the worksheet, cell,
source path, saved Excel value (`cached`), value calculated from the files
(`calculated`) and comparison result (`matches`). The check reads the values
stored in Excel without recalculating formulas or editing the workbook.

After the [Python setup](../README.md), run this command from the repository
root to print the report.

```bash
python -m ticn_analysis.workbook 'Tablitas de datos_3.xlsx'
```

I use a relative tolerance of `1e-12` and an absolute tolerance of `1e-9`
in each quantity’s units. The [validation guide](validation.md) explains
how to run the automated checks.

The [file inventory](../provenance/migration-manifest.json) records the
source and destination of each of the 800 original files. Each SHA-256
checksum lets you check that a file’s contents are unchanged. I keep the
[original analysis scripts](../provenance/original_scripts/) as text and
the [record of their results](../provenance/reference-generation.json)
alongside the inventory. The [transfer record](../provenance/migration-completion.json)
documents the backup and file checks.

I include the logs and layer coordinates needed for Python analysis.
To inspect a trajectory in OVITO, [run a slab simulation](reproduction.md#run-and-analyze-a-surface-case)
and open the resulting `TiCN.anim` file.

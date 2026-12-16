# Trace my results from the simulations to the workbook

I keep the final calculations in [my research workbook](../Tablitas%20de%20datos_3.xlsx).
Use the worksheet names below to follow a result back to the simulation files.
In each folder, A through E run from pure TiC to pure TiN.

| What I studied | Where to find the data | Where to look in Excel |
| --- | --- | --- |
| Lattice parameter and total potential energy at 300 K | [Bulk logs and results](../Temp_Stab/) | `bulk a 300k`, P4:S8 |
| Bulk crystal at 1 K | [Low-temperature runs](../Temp_Stab_1K/) | `Energias Superficiales`, C4:F8 holds the bulk values recorded for the surface study |
| Resistance to compression and shear | [Elastic simulations](../Elastic/) | `Datos Elásticos`, columns D–G for individual runs and J for averages divided by 100 |
| Energy of exposed crystal faces | [Slab simulations](../Surfaces/) | `Energias Superficiales`, columns C, F, J, L and M |
| Heights of Ti and C or N atoms | [Layer coordinates](../Surfaces/100%20Atomic%20Surface%20Analisis/) | `SupAnalys` |

## Find the CN reference calculations

I used three formation energies to adjust the interaction between carbon
and nitrogen. In `bulk a 300k`, these cells give the values in Table 4.

| Structure | Cell | Formation energy (eV/atom) |
| --- | --- | --- |
| C–N dimer, a pair of atoms | I70 | 1.55 |
| Nitrogen next to a vacant site in diamond (NV center) | J96 | 6.17 |
| Nitrogen in diamond (N center) | J110 | 4.09 |

## Follow one bulk result

I used the [300 K TiC log](../Temp_Stab/A-Ti%28C1.0%2CN0.0%29/temp_v1.log)
for the TiC point in Fig. 2. The [plot tutorial](getting-started.md) gives
**4.32617 Å** for the side of the cubic cell. In `bulk a 300k`, P4 holds
that average. It rounds to 4.326 Å in Table 5.

For the formation enthalpy in Fig. 3, start with the same simulation.
R4 gives the total potential energy in eV. In row 9, I divide that total
by 4,096 atoms to get H9. I then subtract the reference energy per atom
for a mixture of 2,048 Ti and 2,048 C atoms. You can check the arithmetic
in Excel with `=H9-(D4+D3)/2`. Cell I9 gives **−0.816 eV per atom** after rounding.

For cases B–E, follow rows 13, 19, 25 and 31. Columns C–E give the atom counts.
I used diamond, bulk titanium and molecular nitrogen for the reference energies
in D3, D4 and D5. The [energy calculation](reproduction.md#understand-the-energy-values)
explains how to weight them for each composition.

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

## Measure the spacing between two layers

For Fig. 5 and Table 8, open `SupAnalys` and compare the first two
[TiC layers](../Surfaces/100%20Atomic%20Surface%20Analisis/TiC/README.md).
C5 gives the mean height of carbon in layer 1. C9 gives the mean height
of titanium in layer 2. Their difference in G4 is about 2.489 Å.

I compared that distance with the bulk spacing of 2.161 Å in K6.
The formula `=100*(G4-K6)/K6` gives **+15.2%** after rounding.
To measure rippling within the first layer instead, take the absolute
difference between the Ti and C heights in C4 and C5. I recorded it in C6.

## Check the source files

I share the [cell-by-cell comparison](../provenance/workbook-audit.json)
so you can inspect all 224 checks. Each record gives the worksheet, cell,
source path, saved Excel value (`cached`), value calculated from the files
(`calculated`) and comparison result (`matches`). The check reads the values
stored in Excel without recalculating formulas or editing the workbook.

After the [Python setup](getting-started.md), run this command from the repository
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

[All guides](README.md) · [Repository guide](../README.md)

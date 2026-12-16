# (110) slabs

I cut the slab along (110). To see how the cut affects the energy, compare each row with the same composition on (100).

I minimized each slab, heated it from 1 to 50 K over 20 picoseconds,
cooled it to 1 K over 20 picoseconds and held it at 1 K for 5 picoseconds.
I controlled pressure along x and y and kept the vacuum gap along z.

## Read Table 7

These are surface energies in J/m² from `Energias Superficiales` in the
[workbook](../../Tablitas%20de%20datos_3.xlsx). Select a case for its starting structure and calculation.
The [surface guide](../README.md) explains how I used OVITO and Excel.

| Case | x | LAMMPS | Unrelaxed | Relaxed | Cells |
| --- | --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.209 | 4.066 | M36:M37 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 7.874 | 3.709 | M39:M40 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 8.946 | 3.293 | M42:M43 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 7.062 | 2.895 | M45:M46 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 2.896 | 2.510 | M48:M49 |

The slab box includes vacuum. Its plotted length tracks the box size.
For the surface energy I use the area of one face and the bulk reference in Excel.

## Recreate my plot

First [set up Python](../../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Surfaces/1k (110)' \
  --kind surface-110 --output runs/plot-surface-110
```

Open `runs/plot-surface-110/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. Compare them with my [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

My [analysis script](analyze_stability.py) joins the first 3 tables
in each log, starting with energy minimization. It skips the first 150
rows and the last row of that combined table. The final 5 ps stage falls
outside this selection. The [Python guide](../../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[All surfaces](../README.md) · [Repository guide](../../README.md)

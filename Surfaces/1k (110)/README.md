# Energy of the (110) surface

I used the (110) cut to test how the surface energy depends on crystal
orientation. For each of the five compositions in Table 7, the relaxed
(110) surface has a higher energy per unit area than the
[(100) surface](../1k%20%28100%29%20Real/README.md).

The archived LAMMPS inputs first minimize the energy of each slab.
They then heat it from 1 to 50 K over 20 picoseconds, cool it to 1 K
over 20 picoseconds and hold it at 1 K for 5 picoseconds. I controlled
pressure along x and y and left space for vacuum along z.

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

I calculated the surface energies in Excel using the area of one face
and the bulk energy per atom. The Python script plots a length calculated
from the entire box volume, including the vacuum.

## Plot the simulation box size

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

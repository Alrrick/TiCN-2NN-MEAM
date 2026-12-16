# Energy of the (110) surface

We compared two cuts of the same crystals to see how orientation affects
surface energy. For all five compositions in Table 7, we found a higher
energy per unit area on the relaxed (110) face than on the
[(100) face](../1k%20%28100%29%20Real/README.md).

After minimizing the slab energy, we heated the slab from 1 to 50 K
over 20 picoseconds, cooled it to 1 K over the next 20 picoseconds and
held it there for 5 picoseconds. We controlled pressure along x and y
and kept the box length along z fixed.

## Read Table 7

I calculated the energies below in `Energias Superficiales` in the
[workbook](../../Tablitas%20de%20datos_3.xlsx). Both energy columns use J/m².
Choose a case to inspect the starting structure, or open the log to see
the energy readings. The [surface guide](../README.md) explains how I
used OVITO and Excel.

| Case | x | LAMMPS | Unrelaxed | Relaxed | Cells |
| --- | --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.209 | 4.066 | M36:M37 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 7.874 | 3.709 | M39:M40 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 8.946 | 3.293 | M42:M43 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 7.062 | 2.895 | M45:M46 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 2.896 | 2.510 | M48:M49 |

## Plot the simulation box size

You can use the Python script to examine how the box size changes with
composition. The plotted length comes from the full box volume, including
the vacuum. For the surface energies above, I used the area of one face
and the bulk energy per atom in Excel.

First [set up Python](../../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Surfaces/1k (110)' \
  --kind surface-110 --output runs/plot-surface-110
```

Open `runs/plot-surface-110/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. You can compare the results with my [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

In my [analysis script](analyze_stability.py), I joined the first 3 tables
in each log, starting with energy minimization. I skipped the first 150
rows and the last row of that combined table. The final 5 ps stage falls
outside this selection. The [Python guide](../../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[All surfaces](../README.md) · [Repository guide](../../README.md)

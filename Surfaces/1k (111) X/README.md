# Energy of the carbon- or nitrogen-terminated (111) surface

I use X to identify the atoms exposed on this (111) face. For TiC, X
means carbon. For TiN, it means nitrogen. In the three intermediate
compositions, the outer layer contains both elements.

For TiC, we obtained **2.340 J/m²** for the relaxed C termination and
**6.280 J/m²** for the [relaxed Ti termination](../1k%20%28111%29%20Ti/README.md).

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
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 2.554 | 2.340 | M78:M79 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 7.056 | 2.944 | M81:M82 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 9.413 | 3.835 | M84:M85 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 8.247 | 4.350 | M87:M88 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 5.227 | 5.098 | M90:M91 |

## Plot the simulation box size

You can use the Python script to examine how the box size changes with
composition. The plotted length comes from the full box volume, including
the vacuum. For the surface energies above, I used the area of one face
and the bulk energy per atom in Excel.

First [set up Python](../../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Surfaces/1k (111) X' \
  --kind surface-111-x --output runs/plot-surface-111-x
```

Open `runs/plot-surface-111-x/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. You can compare the results with my [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

In my [analysis script](analyze_stability.py), I joined the first 2 tables
in each log, starting with energy minimization. I skipped the first 150
rows and the last row of that combined table. The final 5 ps stage falls
outside this selection. The [Python guide](../../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[All surfaces](../README.md) · [Repository guide](../../README.md)

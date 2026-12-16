# Energy of the titanium-terminated (111) surface

We modeled the (111) face with titanium in the outermost layer. You can
compare each result with the [C or N termination](../1k%20%28111%29%20X/README.md)
at the same composition. For TiN, we obtained **2.204 J/m²** for the
relaxed Ti termination and **5.098 J/m²** for the relaxed N termination.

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
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 6.804 | 6.280 | M57:M58 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 9.481 | 5.201 | M60:M61 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 10.201 | 4.331 | M63:M64 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 7.495 | 2.786 | M66:M67 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 2.634 | 2.204 | M69:M70 |

## Plot the simulation box size

You can use the Python script to examine how the box size changes with
composition. The plotted length comes from the full box volume, including
the vacuum. For the surface energies above, I used the area of one face
and the bulk energy per atom in Excel.

First [set up Python](../../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Surfaces/1k (111) Ti' \
  --kind surface-111-ti --output runs/plot-surface-111-ti
```

Open `runs/plot-surface-111-ti/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. You can compare the results with my [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

In my [analysis script](analyze_stability.py), I joined the first 3 tables
in each log, starting with energy minimization. I skipped the first 150
rows and the last row of that combined table. The final 5 ps stage falls
outside this selection. The [Python guide](../../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[All surfaces](../README.md) · [Repository guide](../../README.md)

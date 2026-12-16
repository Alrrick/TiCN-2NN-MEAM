# Bulk crystals at 1 K for the surface study

We simulated the interior of each cubic B1 crystal at 1 K to compare it
with a [slab of the same composition](../Surfaces/README.md). This
comparison lets us estimate the energy cost of exposing a crystal face.
In Section 4.3, we use the energy **per atom in the bulk** and the
**total energy of the slab** in Equation 6.

For Table 5 and Figs. 2–3, use the [300 K simulations](../Temp_Stab/README.md).

## Compare the five compositions

We used 8 × 8 × 8 cubic cells with periodic boundaries in all three
directions. The archived inputs minimize the energy and run two stages
of 50 picoseconds each at 1 K with a pressure target of 0 bar.

I calculated the lattice parameter `a` from the box volume. The potential
energy below covers all 4,096 atoms. You can use the log links to inspect
the readings and the cell addresses to find the bulk entries in
`Energias Superficiales` in the [workbook](../Tablitas%20de%20datos_3.xlsx).

| Case | x | LAMMPS | a (Å) | Potential energy (eV) | Cells |
| --- | --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.32201 | -28261.873 | C4:F4 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 4.30056 | -27898.364 | C5:F5 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 4.28083 | -27630.402 | C6:F6 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 4.26097 | -27335.696 | C7:F7 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 4.23383 | -27094.511 | C8:F8 |

For Table 7, use the bulk reference in column C of each slab’s calculation.
The [TiC (100) example](../docs/research-data.md#follow-one-surface-result)
shows how I used that value to find the surface energy in J/m².

## Recreate my plot

First [set up Python](../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Temp_Stab_1K' \
  --kind bulk-1k --output runs/plot-bulk-1k
```

Open `runs/plot-bulk-1k/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. You can compare the results with my [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

In my [analysis script](analyze_stability.py), I joined the first 2 tables
in each log, starting with energy minimization. I skipped the first 150
rows and the last row of that combined table. The final 50 ps stage falls
outside this selection. The [Python guide](../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[Repository guide](../README.md)

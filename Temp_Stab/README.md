# Lattice parameter and formation enthalpy at 300 K

We used these simulations to calculate the lattice parameter and formation
enthalpy of five TiCₓN₁₋ₓ compositions at 300 K. You can follow both
calculations in Table 5 and compare them with the published measurements
and first-principles calculations cited there.

In Fig. 2, the lattice parameter increases from **4.244 Å for TiN** to
**4.326 Å for TiC**. For equal amounts of carbon and nitrogen, we obtained
**4.289 Å**. In Fig. 3, we report the formation enthalpy per atom for
the same five crystals.

## Compare the five compositions

We modeled each crystal with 8 × 8 × 8 cubic B1 cells and periodic
boundaries in all three directions. The archived inputs minimize the
energy and run two stages of 50 picoseconds each at 300 K with a
pressure target of 0 bar.

I calculated the lattice parameter `a` from the box volume. The potential
energy in the table covers all 4,096 atoms. To calculate the formation
enthalpy per atom, I used reference energies for bulk titanium, diamond
and molecular nitrogen. You can find the calculations in `bulk a 300k`
in the [workbook](../Tablitas%20de%20datos_3.xlsx).

| Case | x | LAMMPS | a (Å) | Potential energy (eV) | Formation enthalpy (eV/atom) | Cells |
| --- | --- | --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.32617 | -28096.709 | -0.816 | P4:S4, I9 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 4.30762 | -27735.647 | -1.040 | P5:S5, I13 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 4.28949 | -27467.081 | -1.286 | P6:S6, I19 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 4.27040 | -27173.248 | -1.526 | P7:S7, I25 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 4.24400 | -26931.360 | -1.779 | P8:S8, I31 |

Follow the [TiC calculation](../docs/research-data.md#follow-one-bulk-result) from the log to Table 5.

## Recreate my plot

First [set up Python](../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Temp_Stab' \
  --kind bulk --output runs/plot-bulk
```

Open `runs/plot-bulk/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. You can compare the results with my [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

In my [analysis script](analyze_stability.py), I joined the first 2 tables
in each log, starting with energy minimization. I skipped the first 150
rows and the last row of that combined table. The final 50 ps stage falls
outside this selection. The [Python guide](../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[Repository guide](../README.md)

# Lattice parameter and formation enthalpy at 300 K

These simulations test how well the Ti–C–N potential describes
the interior of a cubic B1 crystal. Table 5 reports two quantities for
each composition. Fig. 2 shows the lattice parameter, the side length of
one cubic cell. Fig. 3 shows the formation enthalpy per atom relative to
the elements.

At 300 K, the lattice parameter increases from **4.244 Å for TiN** to
**4.326 Å for TiC**. For equal amounts of carbon and nitrogen,
the simulation gives **4.289 Å**. Table 5 compares these results with
measurements and first-principles calculations.

Each box contains 8 × 8 × 8 cells with periodic boundaries in all three directions.
Each archived input minimizes the energy and runs two stages of
50 picoseconds each at 300 K with a pressure target of 0 bar.

## Compare the five compositions

The script calculates `a` from the box volume. The potential energy is the total for
all 4,096 atoms. The workbook calculates the formation enthalpy per atom
using reference energies for bulk titanium, diamond and molecular nitrogen.
The cell addresses below refer to `bulk a 300k` in the
[workbook](../Tablitas%20de%20datos_3.xlsx).

| Case | x | LAMMPS | a (Å) | Potential energy (eV) | Formation enthalpy (eV/atom) | Cells |
| --- | --- | --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.32617 | -28096.709 | -0.816 | P4:S4, I9 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 4.30762 | -27735.647 | -1.040 | P5:S5, I13 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 4.28949 | -27467.081 | -1.286 | P6:S6, I19 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 4.27040 | -27173.248 | -1.526 | P7:S7, I25 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 4.24400 | -26931.360 | -1.779 | P8:S8, I31 |

Follow the [TiC calculation](../docs/research-data.md#follow-one-bulk-result) from the log to Table 5.

## Recreate the lattice parameter plot

First [set up Python](../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Temp_Stab' \
  --kind bulk --output runs/plot-bulk
```

Open `runs/plot-bulk/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. Compare the results with the [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

The [analysis script](analyze_stability.py) joins the first 2 tables
in each log, starting with energy minimization. It skips the first 150
rows and the last row of that combined table. The final 50 ps stage falls
outside this selection. The [Python guide](../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[Repository guide](../README.md)

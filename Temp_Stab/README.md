# Bulk at 300 K

I repeated the crystal in all three directions to model its interior.
Each simulation starts with 8 × 8 × 8 cubic cells. After minimizing the
energy, I ran two stages of 50 picoseconds each at 300 K and 0 bar.

## Compare the five compositions

I calculated the lattice parameter `a`, the side length of one cubic cell,
from the volume of the box. The energy covers all 4,096 atoms. The numbers
below come from the saved logs. The cell addresses refer to
`bulk a 300k` in the [workbook](../Tablitas%20de%20datos_3.xlsx).

| Case | x | LAMMPS | a (Å) | Energy (eV) | Cells |
| --- | --- | --- | --- | --- | --- |
| [A · TiC](A-Ti%28C1.0%2CN0.0%29/README.md) | 1 | [Log](A-Ti%28C1.0%2CN0.0%29/temp_v1.log) | 4.32617 | -28096.709 | P4:S4 |
| [B · TiC₀.₇₅N₀.₂₅](B-Ti%28C0.75%2CN0.25%29/README.md) | 0.75 | [Log](B-Ti%28C0.75%2CN0.25%29/temp_v1.log) | 4.30762 | -27735.647 | P5:S5 |
| [C · TiC₀.₅N₀.₅](C-Ti%28C0.5%2CN0.5%29/README.md) | 0.5 | [Log](C-Ti%28C0.5%2CN0.5%29/temp_v1.log) | 4.28949 | -27467.081 | P6:S6 |
| [D · TiC₀.₂₅N₀.₇₅](D-Ti%28C0.25%2CN0.75%29/README.md) | 0.25 | [Log](D-Ti%28C0.25%2CN0.75%29/temp_v1.log) | 4.27040 | -27173.248 | P7:S7 |
| [E · TiN](E-Ti%28C0.0%2CN1.0%29/README.md) | 0 | [Log](E-Ti%28C0.0%2CN1.0%29/temp_v1.log) | 4.24400 | -26931.360 | P8:S8 |

For Table 5 and Figs. 2–3, see the [TiC calculation](../docs/research-data.md#follow-one-bulk-result).
I used elemental reference energies to calculate the formation enthalpy.

## Recreate my plot

First [set up Python](../docs/getting-started.md), then run this command from the repository root.

```bash
MPLBACKEND=Agg ticn-analyze legacy 'Temp_Stab' \
  --kind bulk --output runs/plot-bulk
```

Open `runs/plot-bulk/lattice_parameter.png`. The same folder holds
`results.txt` and `provenance.json`. Compare them with my [saved table](Resultados.txt)
and [original plot](param_red.png). The table uses a decimal comma.

My [analysis script](analyze_stability.py) joins the first 2 tables
in each log, starting with energy minimization. It skips the first 150
rows and the last row of that combined table. The final 50 ps stage falls
outside this selection. The [Python guide](../docs/python-package.md#reproduce-historical-analysis) explains the settings.

[Repository guide](../README.md)

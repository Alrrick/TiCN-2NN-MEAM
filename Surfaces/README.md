# Surface energies and atomic layers

For Table 7 I cut each crystal into a thin slab and left empty space along
the z axis. Atoms at the surface have fewer neighbours than those inside
the crystal. They can move as the slab relaxes, changing its energy.

## Choose a slab

The numbers in parentheses describe how I cut the crystal. For (111),
I studied two choices of outer layer. Ti means titanium and X means carbon,
nitrogen or both. Select a heading for all five runs or a cell for one case.

| Material | [(100)](1k%20%28100%29%20Real/README.md) | [(110)](1k%20%28110%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/README.md) | [(111) X](1k%20%28111%29%20X/README.md) |
| --- | --- | --- | --- | --- |
| A · TiC | [(100)](1k%20%28100%29%20Real/A-Ti%28C1.0%2CN0.0%29/README.md) | [(110)](1k%20%28110%29/A-Ti%28C1.0%2CN0.0%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/A-Ti%28C1.0%2CN0.0%29/README.md) | [(111) X](1k%20%28111%29%20X/A-Ti%28C1.0%2CN0.0%29/README.md) |
| B · TiC₀.₇₅N₀.₂₅ | [(100)](1k%20%28100%29%20Real/B-Ti%28C0.75%2CN0.25%29/README.md) | [(110)](1k%20%28110%29/B-Ti%28C0.75%2CN0.25%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/B-Ti%28C0.75%2CN0.25%29/README.md) | [(111) X](1k%20%28111%29%20X/B-Ti%28C0.75%2CN0.25%29/README.md) |
| C · TiC₀.₅N₀.₅ | [(100)](1k%20%28100%29%20Real/C-Ti%28C0.5%2CN0.5%29/README.md) | [(110)](1k%20%28110%29/C-Ti%28C0.5%2CN0.5%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/C-Ti%28C0.5%2CN0.5%29/README.md) | [(111) X](1k%20%28111%29%20X/C-Ti%28C0.5%2CN0.5%29/README.md) |
| D · TiC₀.₂₅N₀.₇₅ | [(100)](1k%20%28100%29%20Real/D-Ti%28C0.25%2CN0.75%29/README.md) | [(110)](1k%20%28110%29/D-Ti%28C0.25%2CN0.75%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/D-Ti%28C0.25%2CN0.75%29/README.md) | [(111) X](1k%20%28111%29%20X/D-Ti%28C0.25%2CN0.75%29/README.md) |
| E · TiN | [(100)](1k%20%28100%29%20Real/E-Ti%28C0.0%2CN1.0%29/README.md) | [(110)](1k%20%28110%29/E-Ti%28C0.0%2CN1.0%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/E-Ti%28C0.0%2CN1.0%29/README.md) | [(111) X](1k%20%28111%29%20X/E-Ti%28C0.0%2CN1.0%29/README.md) |

## Follow the surface energy calculation

I examined the slabs by hand in OVITO. In the [workbook](../Tablitas%20de%20datos_3.xlsx), open
`Energias Superficiales`. Column F contains the slab energy, C the reference
energy per bulk atom and J the area of one face. I subtracted the energy
of the same number of bulk atoms and divided by the area of both faces
(Eq. 6). Column M gives the energy in J/m². Table 7 lists the relaxed
value first and the unrelaxed value in parentheses.

- [Trace the TiC (100) calculation](../docs/research-data.md#follow-one-surface-result) to cell M16.
- [Inspect the 1 K bulk simulations](../Temp_Stab_1K/README.md) for the crystal interior.
- [Run a new slab](../docs/reproduction.md#run-and-analyze-a-surface-case) to generate a trajectory for OVITO.
- [Compare TiC and TiN layers](100%20Atomic%20Surface%20Analisis/README.md) to study rippling in Fig. 5 and Table 8.

[Repository guide](../README.md)

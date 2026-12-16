# Surface energies and rippling in cubic TiCₓN₁₋ₓ

I tested the Ti–C–N potential at exposed crystal faces, where atoms have
fewer neighbours than they do inside the crystal. I modeled each face
with a thin slab of crystal separated from its periodic copies by vacuum.
As the atoms move to lower their energy, the surface **relaxes**.

For **Table 7**, I calculated the energy per unit area before and after
relaxation for five compositions. For example, the relaxed TiC (100)
surface has an energy of **3.100 J/m²**, compared with **4.066 J/m²**
for TiC (110).

For **Fig. 5 and Table 8**, I examined the [atomic layers of TiC and TiN (100)](100%20Atomic%20Surface%20Analisis/README.md)
in OVITO. The titanium atoms and their carbon or nitrogen neighbours
settle at different heights. I measured this difference, called **rippling**,
and the spacing between layers.

## Choose a slab

The numbers (100), (110) and (111) describe three ways to cut the
crystal. For (111), I studied two **terminations**, or choices of atoms
in the outermost layer. Ti means titanium. X means carbon, nitrogen or both.

Select a column heading to see all five compositions. Select a number to
open the simulation for that case. Each number is the **relaxed surface
energy in J/m²** from Table 7.

| Material | [(100)](1k%20%28100%29%20Real/README.md) | [(110)](1k%20%28110%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/README.md) | [(111) X](1k%20%28111%29%20X/README.md) |
| --- | --- | --- | --- | --- |
| A · TiC | [3.100](1k%20%28100%29%20Real/A-Ti%28C1.0%2CN0.0%29/README.md) | [4.066](1k%20%28110%29/A-Ti%28C1.0%2CN0.0%29/README.md) | [6.280](1k%20%28111%29%20Ti/A-Ti%28C1.0%2CN0.0%29/README.md) | [2.340](1k%20%28111%29%20X/A-Ti%28C1.0%2CN0.0%29/README.md) |
| B · TiC₀.₇₅N₀.₂₅ | [2.514](1k%20%28100%29%20Real/B-Ti%28C0.75%2CN0.25%29/README.md) | [3.709](1k%20%28110%29/B-Ti%28C0.75%2CN0.25%29/README.md) | [5.201](1k%20%28111%29%20Ti/B-Ti%28C0.75%2CN0.25%29/README.md) | [2.944](1k%20%28111%29%20X/B-Ti%28C0.75%2CN0.25%29/README.md) |
| C · TiC₀.₅N₀.₅ | [2.311](1k%20%28100%29%20Real/C-Ti%28C0.5%2CN0.5%29/README.md) | [3.293](1k%20%28110%29/C-Ti%28C0.5%2CN0.5%29/README.md) | [4.331](1k%20%28111%29%20Ti/C-Ti%28C0.5%2CN0.5%29/README.md) | [3.835](1k%20%28111%29%20X/C-Ti%28C0.5%2CN0.5%29/README.md) |
| D · TiC₀.₂₅N₀.₇₅ | [1.808](1k%20%28100%29%20Real/D-Ti%28C0.25%2CN0.75%29/README.md) | [2.895](1k%20%28110%29/D-Ti%28C0.25%2CN0.75%29/README.md) | [2.786](1k%20%28111%29%20Ti/D-Ti%28C0.25%2CN0.75%29/README.md) | [4.350](1k%20%28111%29%20X/D-Ti%28C0.25%2CN0.75%29/README.md) |
| E · TiN | [1.338](1k%20%28100%29%20Real/E-Ti%28C0.0%2CN1.0%29/README.md) | [2.510](1k%20%28110%29/E-Ti%28C0.0%2CN1.0%29/README.md) | [2.204](1k%20%28111%29%20Ti/E-Ti%28C0.0%2CN1.0%29/README.md) | [5.098](1k%20%28111%29%20X/E-Ti%28C0.0%2CN1.0%29/README.md) |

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

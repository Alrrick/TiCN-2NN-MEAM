# Surface energies and rippling in cubic TiCₓN₁₋ₓ

We tested how well the Ti–C–N potential describes atoms at a crystal
surface, where they have fewer neighbours than in the interior. We
modeled each surface with a thin slab of crystal and a vacuum gap between
the slab and its periodic copies. As the atoms move to lower their energy,
the surface **relaxes**.

In **Table 7**, we report the energy per unit area before and after
relaxation for five compositions. For TiC, for example, the relaxed
surface energy is **3.100 J/m²** on (100) and **4.066 J/m²** on (110).

For **Fig. 5 and Table 8**, I inspected the [atomic layers of TiC and TiN (100)](100%20Atomic%20Surface%20Analisis/README.md)
by hand in OVITO. I measured the spacing between layers and the difference
in mean height between titanium and its carbon or nitrogen neighbours
within each layer. We call this height difference **rippling**.

## Choose a slab

The numbers (100), (110) and (111) describe how we cut the crystal.
For (111), we studied two **terminations**. In one, titanium forms the
outermost layer. In the other, the outermost layer contains carbon,
nitrogen or both. I label these terminations Ti and X.

Each number below is a **relaxed surface energy in J/m²** from Table 7.
Select a value to see the calculation for that slab, or a column heading
to compare all five compositions.

| Material | [(100)](1k%20%28100%29%20Real/README.md) | [(110)](1k%20%28110%29/README.md) | [(111) Ti](1k%20%28111%29%20Ti/README.md) | [(111) X](1k%20%28111%29%20X/README.md) |
| --- | --- | --- | --- | --- |
| A · TiC | [3.100](1k%20%28100%29%20Real/A-Ti%28C1.0%2CN0.0%29/README.md) | [4.066](1k%20%28110%29/A-Ti%28C1.0%2CN0.0%29/README.md) | [6.280](1k%20%28111%29%20Ti/A-Ti%28C1.0%2CN0.0%29/README.md) | [2.340](1k%20%28111%29%20X/A-Ti%28C1.0%2CN0.0%29/README.md) |
| B · TiC₀.₇₅N₀.₂₅ | [2.514](1k%20%28100%29%20Real/B-Ti%28C0.75%2CN0.25%29/README.md) | [3.709](1k%20%28110%29/B-Ti%28C0.75%2CN0.25%29/README.md) | [5.201](1k%20%28111%29%20Ti/B-Ti%28C0.75%2CN0.25%29/README.md) | [2.944](1k%20%28111%29%20X/B-Ti%28C0.75%2CN0.25%29/README.md) |
| C · TiC₀.₅N₀.₅ | [2.311](1k%20%28100%29%20Real/C-Ti%28C0.5%2CN0.5%29/README.md) | [3.293](1k%20%28110%29/C-Ti%28C0.5%2CN0.5%29/README.md) | [4.331](1k%20%28111%29%20Ti/C-Ti%28C0.5%2CN0.5%29/README.md) | [3.835](1k%20%28111%29%20X/C-Ti%28C0.5%2CN0.5%29/README.md) |
| D · TiC₀.₂₅N₀.₇₅ | [1.808](1k%20%28100%29%20Real/D-Ti%28C0.25%2CN0.75%29/README.md) | [2.895](1k%20%28110%29/D-Ti%28C0.25%2CN0.75%29/README.md) | [2.786](1k%20%28111%29%20Ti/D-Ti%28C0.25%2CN0.75%29/README.md) | [4.350](1k%20%28111%29%20X/D-Ti%28C0.25%2CN0.75%29/README.md) |
| E · TiN | [1.338](1k%20%28100%29%20Real/E-Ti%28C0.0%2CN1.0%29/README.md) | [2.510](1k%20%28110%29/E-Ti%28C0.0%2CN1.0%29/README.md) | [2.204](1k%20%28111%29%20Ti/E-Ti%28C0.0%2CN1.0%29/README.md) | [5.098](1k%20%28111%29%20X/E-Ti%28C0.0%2CN1.0%29/README.md) |

## Follow the surface energy calculation

You can follow my calculation in `Energias Superficiales` in the
[workbook](../Tablitas%20de%20datos_3.xlsx). Column F gives the total
slab energy, C the reference energy per bulk atom and J the area of one face.

Following Eq. 6, I subtracted the energy of the same number of bulk atoms
from the slab energy. I then divided the difference by the combined area
of the two faces. Column M gives the result in J/m². In Table 7, we list
the relaxed value first and the unrelaxed value in parentheses.

- [Trace the TiC (100) calculation](../docs/research-data.md#follow-one-surface-result) to cell M16.
- [Inspect the 1 K bulk simulations](../Temp_Stab_1K/README.md) for the crystal interior.
- [Run a new slab](../docs/reproduction.md#run-and-analyze-a-surface-case) to generate a trajectory for OVITO.
- [Compare TiC and TiN layers](100%20Atomic%20Surface%20Analisis/README.md) to study rippling in Fig. 5 and Table 8.

[Repository guide](../README.md)

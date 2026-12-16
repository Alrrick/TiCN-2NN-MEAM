# 2NN MEAM potential for titanium carbonitride (TiCₓN₁₋ₓ)

[![Paper DOI](https://img.shields.io/badge/DOI-10.1016%2Fj.commatsci.2023.112615-blue)](https://doi.org/10.1016/j.commatsci.2023.112615)
[![Python analysis](https://github.com/Alrrick/TiCN-2NN-MEAM/actions/workflows/python.yml/badge.svg)](https://github.com/Alrrick/TiCN-2NN-MEAM/actions/workflows/python.yml)

My coauthors and I developed **a new set of 2NN MEAM parameters for the
Ti–C–N system**. You can use this potential in molecular dynamics simulations
of cubic titanium carbonitride, both inside the crystal and at its surfaces.
The same parameters cover any carbon-to-nitrogen ratio, from titanium
nitride (TiN) to titanium carbide (TiC).

Here I share the potential files, LAMMPS inputs, Python code and data behind
[our paper](https://doi.org/10.1016/j.commatsci.2023.112615).
To use the model, download **[TiCN.meam](https://raw.githubusercontent.com/Alrrick/TiCN-2NN-MEAM/main/TiCN.meam)**
and **[library.meam](https://raw.githubusercontent.com/Alrrick/TiCN-2NN-MEAM/main/library.meam)** together.

**[Download the results workbook](https://raw.githubusercontent.com/Alrrick/TiCN-2NN-MEAM/main/Tablitas%20de%20datos_3.xlsx)** ·
**[Make your first plot](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/getting-started.md)** ·
**[Run a simulation](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/reproduction.md)** ·
**[Adapt the method to another material](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/other-materials.md)**

## How we developed and tested the potential

We used the second nearest neighbor modified embedded atom method
(2NN MEAM) to describe how the atoms interact. We started with
[Kim and Lee’s Ti–C and Ti–N potentials](https://doi.org/10.1016/j.actamat.2008.03.027)
and adjusted them using published values for the lattice parameter
(the side length of a cubic cell) and the bulk modulus (resistance to
compression).

To describe the C–N interaction, we calculated energies using density
functional theory (DFT). We refined the fit using
[formation energies for a C–N pair and two defects in diamond](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/research-data.md#find-the-cn-reference-calculations).
We also accounted for how a third atom affects the interaction between
two neighbours.

We tested the potential at **five compositions** in the cubic B1 structure,
also known as the rock salt structure. Our lattice parameters and elastic
properties agreed with published measurements and first-principles
calculations. For TiC at 300 K, we obtained **4.326 Å**, within the
experimental range of 4.325–4.3274 Å in Table 5. The earlier Ti–C
potential gave 4.420 Å.

For each composition, we calculated the formation enthalpy and the
surface energies of the (100), (110) and (111) faces. On the (100) faces
of TiC and TiN, we also measured **rippling**, the difference in mean
height between titanium atoms and their carbon or nitrogen neighbours
in the same layer.

Our results support using the potential to interpret experiments on bulk
crystals and their surfaces. In the paper, we also proposed studying
thermal properties at room temperature and above as a next step.

## Find a result from the paper

I organized the files by the property we studied. Use the table below
to go from a figure or table in the paper to its simulation files and
calculations. You can open the [workbook](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Tablitas%20de%20datos_3.xlsx)
in Excel or LibreOffice Calc. I kept the original worksheet names.

| In the paper | What we calculated or used | Files and worksheet |
| --- | --- | --- |
| Table 1 | Parameters for Ti, C and N | [Element library](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/library.meam) and [element settings](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/TiCN.meam) |
| Tables 2–3 | Interactions between pairs of elements and screening by a third atom | [Potential parameters](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/TiCN.meam) |
| Table 4 | Formation energies used to adjust the C–N interaction | [C–N dimer and defects in diamond](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/research-data.md#find-the-cn-reference-calculations) · `bulk a 300k`, I70, J96 and J110 |
| Fig. 1, Table 5 and Fig. 2 | Crystal structures and lattice parameter at 300 K | [Bulk simulations](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/README.md) · `bulk a 300k`, O4:S8 |
| Table 5 and Fig. 3 | Formation enthalpy at 300 K | [Bulk energies and elemental references](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/research-data.md#follow-one-bulk-result) · `bulk a 300k`, D3:D5 and column I |
| Table 6 and Fig. 4 | Elastic constants and bulk modulus | [Elastic simulations](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/README.md) · `Datos Elásticos`, columns D–G and J |
| Section 4.3 | Bulk crystal at 1 K for the surface study | [Low-temperature simulations](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/README.md) · `Energias Superficiales`, C4:F8 |
| Eq. 6 and Table 7 | Surface energies before and after relaxation | [Three crystal faces and two (111) terminations](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Surfaces/README.md) · `Energias Superficiales`, column M |
| Fig. 5 and Table 8 | Rippling and layer spacing on TiC and TiN (100) | [TiC and TiN layers](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Surfaces/100%20Atomic%20Surface%20Analisis/README.md) · `SupAnalys` |

I used Python to read the LAMMPS logs, inspected the surfaces by hand in
OVITO and completed the calculations in Excel. In the [research data guide](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/research-data.md),
I trace individual TiC results from the simulation files to the workbook cells.

## Choose a composition

In TiCₓN₁₋ₓ, `x` is the fraction of carbon among the carbon and nitrogen atoms.
At `x = 0.5`, for example, there are as many carbon atoms as nitrogen atoms.
For the three mixed compositions, we started with TiC and replaced randomly
chosen carbon atoms with nitrogen. I use the same letters A–E throughout
the repository.

| Case and material | x | Bulk at 300 K | Bulk at 1 K | Stiffness |
| --- | --- | --- | --- | --- |
| A · TiC | 1 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/A-Ti%28C1.0%2CN0.0%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/A-Ti%28C1.0%2CN0.0%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/A-Ti%28C1.0%2CN0.0%29/README.md) |
| B · TiC₀.₇₅N₀.₂₅ | 0.75 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/B-Ti%28C0.75%2CN0.25%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/B-Ti%28C0.75%2CN0.25%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/B-Ti%28C0.75%2CN0.25%29/README.md) |
| C · TiC₀.₅N₀.₅ | 0.5 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/C-Ti%28C0.5%2CN0.5%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/C-Ti%28C0.5%2CN0.5%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/C-Ti%28C0.5%2CN0.5%29/README.md) |
| D · TiC₀.₂₅N₀.₇₅ | 0.25 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/D-Ti%28C0.25%2CN0.75%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/D-Ti%28C0.25%2CN0.75%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/D-Ti%28C0.25%2CN0.75%29/README.md) |
| E · TiN | 0 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/E-Ti%28C0.0%2CN1.0%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/E-Ti%28C0.0%2CN1.0%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/E-Ti%28C0.0%2CN1.0%29/README.md) |

For [surface simulations](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Surfaces/README.md), choose a composition and
a crystal face. The temperatures in the table apply to the bulk simulations.
We calculated stiffness separately by stretching and shearing crystals
after minimizing their energy.

## Use the potential in LAMMPS

Keep [library.meam](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/library.meam) and [TiCN.meam](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/TiCN.meam)
in the same run folder. The library describes the individual elements.
The potential file specifies how they interact in the Ti–C–N system.

In your LAMMPS input, set the units before reading the structure.
Then specify the pair style and coefficients.

```text
units metal
# Read the structure here, as in the run guide.
pair_style meam
pair_coeff * * library.meam Ti C N TiCN.meam Ti C N
```

The first `Ti C N` sets the order of elements in the potential. The second
maps atom types 1, 2 and 3 to Ti, C and N. My archived inputs use `meam/c`.
See the [run guide](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/reproduction.md#before-you-start) for version details.

## Explore the repository

- [Guides](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/README.md) cover setup, analysis commands and new simulations.
- [Python source](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/src/README.md) shows how I read the logs and analyzed the atomic coordinates.
- [Original scripts and file records](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/provenance/README.md) let you trace the data and calculations.
- [Tests](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/tests/README.md) and the [GitHub workflow](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/.github/workflows/README.md) show how I check the analysis.

## Cite the paper

A. Araya-Barr, G. García, I. Arias-Camacho, C. Espinoza, Byeong-Joo Lee and
E. Ramos-Moore. [Second nearest neighbor modified embedded atom method interatomic potentials for TiCₓN₁₋ₓ ternary systems](https://doi.org/10.1016/j.commatsci.2023.112615).
*Computational Materials Science* **231** (2024), 112615.

If you use the potential, code or data, please cite our paper. I included
[citation metadata](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/CITATION.cff) for reference managers.

I retained the original credits in adapted files. I have not selected a
reuse license. The publisher PDF, large trajectories and compiled LAMMPS
programs remain outside Git.

# 2NN MEAM potential for titanium carbonitride (TiCₓN₁₋ₓ)

[![Paper DOI](https://img.shields.io/badge/DOI-10.1016%2Fj.commatsci.2023.112615-blue)](https://doi.org/10.1016/j.commatsci.2023.112615)
[![Python analysis](https://github.com/Alrrick/TiCN-2NN-MEAM/actions/workflows/python.yml/badge.svg)](https://github.com/Alrrick/TiCN-2NN-MEAM/actions/workflows/python.yml)

[Araya-Barr et al.](https://doi.org/10.1016/j.commatsci.2023.112615)
developed a new set of **2NN MEAM parameters for the Ti–C–N system**.
The potential describes the interior and surfaces of cubic titanium
carbonitride across the full range of compositions, from titanium
nitride (TiN) to titanium carbide (TiC).

This repository contains the potential, LAMMPS inputs, simulation logs,
Python code and results from the study. To run a simulation, download both
**[TiCN.meam](https://raw.githubusercontent.com/Alrrick/TiCN-2NN-MEAM/main/TiCN.meam)**
and **[library.meam](https://raw.githubusercontent.com/Alrrick/TiCN-2NN-MEAM/main/library.meam)**.

**[Download the results workbook](https://raw.githubusercontent.com/Alrrick/TiCN-2NN-MEAM/main/Tablitas%20de%20datos_3.xlsx)** ·
**[Plot the saved results](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/getting-started.md)** ·
**[Run a simulation](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/reproduction.md)** ·
**[Adapt the method to another material](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/other-materials.md)**

## How the potential works

An interatomic potential describes how atoms interact in a molecular
dynamics simulation. This study used the second nearest neighbor modified
embedded atom method (2NN MEAM).

The team adapted [Kim and Lee’s Ti–C and Ti–N potentials](https://doi.org/10.1016/j.actamat.2008.03.027)
using published values for the lattice parameter (the side length of a
cubic cell) and bulk modulus (resistance to compression). To describe the
C–N interaction, the team calculated energies with density functional
theory (DFT) and refined the fit using
[formation energies for a C–N pair and two defects in diamond](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/research-data.md#find-the-cn-reference-calculations).
The model also accounts for how a third atom affects the interaction
between two neighbours.

## What the study found

The study tested **five compositions** with the cubic B1 structure, the
same arrangement of atoms found in rock salt. The calculated lattice
parameters and elastic properties agreed with published measurements and
first-principles calculations. For TiC at 300 K, the model gave **4.326 Å**,
within the experimental range of 4.325–4.3274 Å in Table 5. The earlier
Ti–C potential gave 4.420 Å.

The paper reports the formation enthalpy of each composition and the
surface energies of the (100), (110) and (111) faces. On the (100) faces
of TiC and TiN, titanium atoms and their carbon or nitrogen neighbours
settled at different heights.
The difference between their mean heights in one layer is called **rippling**.

These results support using the potential to interpret experiments on
bulk crystals and their surfaces. The paper proposes further studies of
thermal properties at room temperature and above.

## Find a result from the paper

Open the [Excel workbook](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Tablitas%20de%20datos_3.xlsx) in Excel or LibreOffice Calc.
The table uses the original worksheet names.

| In the paper | Property or parameter | Files and worksheet |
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

The Python scripts read the LAMMPS logs. The surface analysis also involved
manual inspection in OVITO and calculations in Excel. The
[research data guide](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/research-data.md) traces individual results
from the simulation files to the workbook cells.

## Choose a composition

In TiCₓN₁₋ₓ, `x` is the fraction of carbon among the carbon and nitrogen atoms.
At `x = 0.5`, for example, there are as many carbon atoms as nitrogen atoms.
The three mixed compositions started as TiC crystals. The researchers
replaced randomly selected carbon atoms with nitrogen until each crystal
reached its target composition. The folder labels A–E identify the same
five compositions throughout the repository.

| Case and material | x | Bulk at 300 K | Bulk at 1 K | Stiffness |
| --- | --- | --- | --- | --- |
| A · TiC | 1 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/A-Ti%28C1.0%2CN0.0%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/A-Ti%28C1.0%2CN0.0%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/A-Ti%28C1.0%2CN0.0%29/README.md) |
| B · TiC₀.₇₅N₀.₂₅ | 0.75 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/B-Ti%28C0.75%2CN0.25%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/B-Ti%28C0.75%2CN0.25%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/B-Ti%28C0.75%2CN0.25%29/README.md) |
| C · TiC₀.₅N₀.₅ | 0.5 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/C-Ti%28C0.5%2CN0.5%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/C-Ti%28C0.5%2CN0.5%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/C-Ti%28C0.5%2CN0.5%29/README.md) |
| D · TiC₀.₂₅N₀.₇₅ | 0.25 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/D-Ti%28C0.25%2CN0.75%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/D-Ti%28C0.25%2CN0.75%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/D-Ti%28C0.25%2CN0.75%29/README.md) |
| E · TiN | 0 | [300 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab/E-Ti%28C0.0%2CN1.0%29/README.md) | [1 K](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Temp_Stab_1K/E-Ti%28C0.0%2CN1.0%29/README.md) | [Elastic](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Elastic/E-Ti%28C0.0%2CN1.0%29/README.md) |

For [surface simulations](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/Surfaces/README.md), choose both a composition and a crystal face.
The temperatures in the table apply to the bulk simulations. The elastic
calculations used separate, energy-minimized structures.

## Use the potential in LAMMPS

Keep [library.meam](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/library.meam) and [TiCN.meam](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/TiCN.meam)
in the same run folder. The library describes the individual elements.
The potential file specifies how they interact in the Ti–C–N system.

These lines belong in a LAMMPS input file. Set the units before reading the
structure and the pair settings after reading it.

```text
units metal
# Read the structure here, as in the run guide.
pair_style meam
pair_coeff * * library.meam Ti C N TiCN.meam Ti C N
```

The first `Ti C N` sets the order of elements in the potential. The second
maps atom types 1, 2 and 3 to Ti, C and N. The archived inputs use `meam/c`.
See the [run guide](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/reproduction.md#setup) for version details.

## Explore the repository

- [Guides](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/docs/README.md) cover setup, analysis commands and new simulations.
- [Python source](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/src/README.md) contains the routines for reading logs and analyzing atomic coordinates.
- [Original scripts and file records](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/provenance/README.md) document the source of each dataset and calculation.
- [Tests](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/tests/README.md) and the [GitHub workflow](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/.github/workflows/README.md) check the analysis against saved results and independent examples.

## Cite the paper

A. Araya-Barr, G. García, I. Arias-Camacho, C. Espinoza, Byeong-Joo Lee and
E. Ramos-Moore. [Second nearest neighbor modified embedded atom method interatomic potentials for TiCₓN₁₋ₓ ternary systems](https://doi.org/10.1016/j.commatsci.2023.112615).
*Computational Materials Science* **231** (2024), 112615.

Please cite the paper when using the potential, code or data.
[Citation metadata](https://github.com/Alrrick/TiCN-2NN-MEAM/blob/main/CITATION.cff) is available for reference managers.

Adapted files retain their original credits. The repository has no reuse
license yet. The publisher PDF, large trajectories and compiled LAMMPS
programs remain outside Git.

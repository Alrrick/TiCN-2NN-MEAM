# Compare my workbook with the saved simulations

I checked 224 cells in `Tablitas de datos_3.xlsx`. The saved calculations
match 184 of them, including all 40 slab energy values I checked.
The other 40 cells use bulk values that differ from my 1 K analysis.

This matters because I subtract the bulk energy when I calculate surface
energy. Even if you start with the same slab energy, changing the bulk
reference changes the answer. I kept the original workbook so you can
trace that difference. The [run guide](reproduction.md) explains the formula.

## What the corrected data resolves

- All 35 case copies of each potential agree with the root copies. Ti–C uses
  `re(1,2)=2.161`, `alpha(1,2)=4.61286`; Ti–N uses `re(1,3)=2.1169`,
  `alpha(1,3)=4.87483`.
- The 300 K TiC lattice parameter is 4.326168595921822 Å using the supplied script's
  selection. The separate 1 K value is 4.3220124949923715 Å.
- The saved TiC elastic bulk modulus is 258.996497097906 GPa.
- All 30 primary thermal logs are complete: ten bulk logs have three blocks each,
  and twenty surface logs have four blocks each. This includes the formerly
  incomplete (110) composition with x=0.75.
- Corrected (100), (110), and Ti-terminated (111) scripts select three initial
  blocks; X-terminated (111) and both bulk scripts select two. All retain
  `[150:-1]`. Original-script outputs match all six saved stability tables exactly.

## Workbook comparisons

`Tablitas de datos_3.xlsx` is the supplied research record, not a freshly generated
spreadsheet. Its bytes, formulas, formatting, and cached values are preserved.
The read-only audit compares identifiable cells against the corrected data:

| Worksheet and checked values | Matching comparisons |
| --- | --- |
| `bulk a 300k`, P4:S8: lattice/energy means and SDs | 20 / 20 |
| `Datos Elásticos`: 14 saved runs × four properties, plus 20 averages / 100 | 76 / 76 |
| `SupAnalys`: four layers for TiC and TiN, six values per layer | 48 / 48 |
| `Energias Superficiales`: initial and analyzed slab energies | 40 / 40 |
| `Energias Superficiales`: 1 K bulk statistics and per-atom references | 0 / 40 |

The comparison tolerance is `rel_tol=1e-12`, `abs_tol=1e-9` in each field's units.
The full 224-cell report, including source paths and numerical differences, is
`provenance/workbook-audit.json`. After the [README setup](../README.md), run this from the repository root to print the comparison.

```bash
python -m ticn_analysis.workbook 'Tablitas de datos_3.xlsx'
```

The 40 mismatches are the 20 cells C4:F8 and the 20 per-atom bulk-reference cells
in column C of the four surface tables. For example, the workbook's C4 is
4.33001212851968 Å, while the supplied 1 K TiC analysis gives 4.3220124949923715 Å.
For x=0.5, E6 contains -27646.9193031161 eV, while the supplied 1 K analysis gives
-27630.40157223796 eV. These differences are retained and documented; substituting
new references would change the published-record surface energies.

Other inherited workbook content also needs care:

- `bulk a 300k` still contains “A 1K” labels and older values in C39:D43; its
  P4:S8 table matches the 300 K logs.
- `Datos Elásticos` keeps older comparison values in D32:D55 alongside the
  corrected main table.
- Surface-energy conversion formulas use `4.155/0.259`; the Python CLI uses
  16.02176634 J/m² per eV/Å². They are not numerically identical.
- Cached values are inspected, not recalculated. This audit does not prove every
  spreadsheet formula or every published table correct.

## Scientific limits still present

Bulk and surface inputs target 0 bar. Surface inputs retain their supplied
20 ps heating, 20 ps cooling, and 5 ps hold stages. The historical Python selection
includes early stages rather than exclusively the final production stage.
Slab volume includes vacuum, so the historical surface `a` is a diagnostic length,
not a physical lattice parameter. Pooled layer SDs are not confidence intervals,
and the historical width-error expression depends on the coordinate origin.

The archive does not contain the full potential-fitting history, all DFT and
reference-material runs, structure-generation seeds, or a complete explanation
of the layer-export timeline. I have not rerun the full study.

## Local files and Git

Trajectories (`*.anim`), compiled `lmp_mpi` programs, and `restart.equil` files
are retained locally at their mapped case paths and excluded from Git. PDFs,
Python caches/environments, generated reports, and `runs/` remain ignored.
Public clones need the tracked logs and coordinate exports for analysis; they
do not need the trajectories or executables. No reuse license has been selected.
Existing attribution in adapted LAMMPS files is preserved.

## How I organized the files

I moved my corrected research files from `Real_Data` on 2026-11-06.
The earlier files remain in Git commit `b24ae81` and a local backup.

| Supplied source | Active destination | Meaning |
| --- | --- | --- |
| `Temp_Stab_3` | `Temp_Stab` | Bulk at 300 K |
| `Temp_Stab_3_1K` | `Temp_Stab_1K` | Bulk at 1 K |
| `Elastic_3` | `Elastic` | Static elastic calculations, with 14 saved versioned logs |
| `Surfaces_3` | `Surfaces` | Four slab orientations/terminations and layer exports |
| `Tablitas de datos_3.xlsx` | Root workbook with the same name | Original corrected workbook, unchanged |

The source contains 800 files totaling 8,901,996,855 bytes. Each has a destination
and SHA-256 hash in `provenance/migration-manifest.json`. All seven original Python
scripts are preserved byte-for-byte under `provenance/original_scripts` with
`.py.txt` extensions. The installed package implements their numerical selections
without restoring duplicated analysis code. The extension identifies source
provenance rather than a second maintained implementation.

The old `Tablitas de datos BulkCorrected.xlsx` has been retired from the active
layout. The root copy of `Tablitas de datos_3.xlsx` was already identical to the
source copy, so the migration preserved it without resaving it. The rejected
`Surfaces/1k (100) Real/A-Ti(C1.0,N0.0) Bad` case is absent from the corrected
source and was removed from the active tree; its files remain in the previous
dataset backup and Git history.

`provenance/migration-completion.json` records final three-way checksum
verification, source-folder deletion, and the external backup location. The
backup contains both the full corrected source and the previous local datasets.

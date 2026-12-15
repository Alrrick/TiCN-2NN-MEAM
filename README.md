# Learn to simulate titanium carbonitride

I studied how the size of a titanium carbonitride crystal cell changes as
carbon replaces nitrogen. In this guide, I’ll show you how to make a plot
from five saved simulations and read the trend yourself.

Titanium carbonitride contains titanium (Ti), carbon (C), and nitrogen (N).
I write its composition as **TiCₓN₁₋ₓ**. The number `x` tells you how much of the
carbon/nitrogen part is carbon. For example, `x = 1` gives TiC, `x = 0` gives
TiN, and `x = 0.5` gives equal amounts of carbon and nitrogen.

I use **LAMMPS** to simulate atoms and **Python** to read the results and draw
plots. The potential is the mathematical model that tells LAMMPS how the atoms
interact. My model uses **2NN MEAM**, short for *second nearest neighbor modified
embedded atom method*.

## Make your first plot

I suggest starting with the saved data. You can make a plot without running a
new atom simulation or installing LAMMPS.

You need Git and Python 3.10 or newer, including Python's `venv` and `pip` tools. The commands
below use a **Bash terminal** on Linux, macOS, or Windows through WSL. A terminal
is a window where you type commands. Run each line in order in the same terminal.

### 1. Download the repository

```bash
git clone https://github.com/Alrrick/TiCN-2NN-MEAM.git
cd TiCN-2NN-MEAM
```

`git clone` downloads the files. `cd` changes the folder you are working in.
I call the folder containing this README the **repository root**.

### 2. Set up Python

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -c requirements-lock.txt -r requirements.txt
```

I use a **virtual environment**, named `.venv`, to keep this project's Python
packages together. The last line installs the local `ticn-analysis` package and its tested
dependencies: NumPy for calculations, SciPy for optional historical fits, and
Matplotlib for plots. You need internet access for this step.

### 3. Run the analysis

```bash
cd Temp_Stab
MPLBACKEND=Agg python analyze_stability.py
```

A log records what happened during a simulation. The script reads the saved logs for five compositions. It prints results and
creates three files in `Temp_Stab`:

| New file | What you get |
| --- | --- |
| `lattice_parameter.png` | A plot of crystal cell size against carbon content |
| `results.txt` | The values used in the analysis |
| `provenance.json` | A record of the files, settings and software I used for the calculation |

Open the PNG with an image viewer and the text file with a text editor.
`MPLBACKEND=Agg` saves the plot without opening a plot window. If your computer
supports plot windows, you can instead run `python analyze_stability.py`.
Running this script again replaces these three files.

### 4. Read the output

A crystal has a repeating pattern of atoms. The **lattice parameter**, `a`, is
the size of the repeating cubic cell. I measure it in ångströms (`Å`), where
1 Å = 0.0000000001 metres.

| Column in `results.txt` | Meaning |
| --- | --- |
| `x` | Carbon fraction, from 0 to 1 |
| `a` | Average lattice parameter in Å |
| `err_a` | Spread of the sampled lattice parameters |
| `en_pot` | Average total potential energy in electronvolts (eV) |
| `err_en_pot` | Spread of the sampled potential energies |

I kept the original number format: `4,33` means `4.33`. The `err_` columns are
**standard deviations**, which describe how much the samples vary. They do not
measure the accuracy of the whole model.

For the saved TiC bulk log at 300 K, you should get `a` close to **4.32617 Å**. This is a
check that the saved-data analysis works. I explain its sampling limits in the
[run guide](docs/reproduction.md).

Look at the two ends of the graph. TiN is on the left and TiC is on the
right. The points show how the average cell size changes with carbon content.
The bars show the spread of the samples. The line labelled “Reference” gives
you a straight line to compare with the points.

## Choose which part of a simulation to study

The first plot repeats my original analysis. It uses early rows from each
log and leaves out the last 50 ps. For a new study, I use `ticn-analyze`,
a command that lets me choose which readings to include.

If you followed step 3, return from `Temp_Stab` to the repository root now.

```bash
cd ..
```

A log has separate tables for different stages of the run. I call each table
a **thermo block**. Try selecting the third block from the TiC log.

```bash
ticn-analyze bulk 'Temp_Stab/A-Ti(C1.0,N0.0)/temp_v1.log' \
  --block 3 --cells 8 8 8 --geometry cubic-bulk \
  --start 150 --output runs/bulk-tic.json
```

This skips the first 150 rows of block 3 and keeps the rest. I chose this
range to show how the command works. Check that the system has settled
before using a range for research.

Open `runs/bulk-tic.json` in a text editor. JSON is a text format that pairs
names with values. Look for `lattice_mean_angstrom` and compare it with
the TiC point on your plot. The two calculations use different parts of the
run, so their averages can differ. To repeat the command, choose a new output
name or add `--overwrite` to replace the previous report.

See the [Python package guide](docs/python-package.md) for bulk, surface, layer,
and legacy commands, the Python API, and development checks.

## Find my final results and potential files

The corrected source workbook is **`Tablitas de datos_3.xlsx`**. I preserve it
exactly as supplied; some cells still contain older values or labels, documented
in the [workbook audit](docs/archive-audit.md).
You can open this workbook with Excel or LibreOffice Calc. I share the potential
in **`TiCN.meam` and `library.meam`**, both in the repository root. Use them
together. Copies inside the case folders keep the original inputs working.

I keep the 300 K bulk runs in `Temp_Stab` and the 1 K runs in `Temp_Stab_1K`.
The workbook’s slab energies agree with the saved results. Its 1 K bulk
references differ, which affects the surface energies you calculate.

I have not verified a single command sequence that
recreates every published table. See [what the archive contains and what is
missing](docs/archive-audit.md) before comparing a new run with my final results.

## Choose your next step

| What you want to do | Where I explain it |
| --- | --- |
| Run a new LAMMPS simulation | [Run guide](docs/reproduction.md) |
| Study stiffness or surfaces | [Run guide](docs/reproduction.md) |
| Understand differences from the paper | [Archive notes](docs/archive-audit.md) |
| Work with another material | [Guide to other materials](docs/other-materials.md) |
| Check the Python analysis | [Validation guide](docs/validation.md) |

## Find your way around the files

| Folder or file | What I keep there |
| --- | --- |
| `Temp_Stab/` | Bulk crystal simulations at 300 K and the first-plot example |
| `Temp_Stab_1K/` | Separate bulk crystal simulations at 1 K |
| `Elastic/` | Calculations of how the crystal responds to stretching and shear |
| `Surfaces/1k (100) Real/` | Slabs with a (100) surface |
| `Surfaces/1k (110)/` | Slabs with a (110) surface; corrected logs are complete |
| `Surfaces/1k (111) Ti/` | (111) slabs with titanium on the outer surface |
| `Surfaces/1k (111) X/` | (111) slabs with carbon or nitrogen on the outer surface |
| `Surfaces/100 Atomic Surface Analisis/` | Positions of atoms in surface layers |

A **slab** is a thin piece of crystal with empty space around it. The numbers
(100), (110), and (111) describe different ways to cut a crystal surface.
In these files, `X` means carbon, nitrogen, or a mixture of both.

I label the five composition folders A–E: A has `x = 1`, B has `0.75`, C has
`0.5`, D has `0.25`, and E has `0`. Atom types are **1 = Ti, 2 = C, 3 = N**.
I kept the original folder names because the simulation inputs refer to them.

## If something goes wrong

| Message or problem | What to try |
| --- | --- |
| `python3: command not found` | Install Python 3.10 or newer, then open a new terminal. |
| `No module named venv` or an `ensurepip` error | Install your system's Python venv support, then repeat step 2. |
| `No module named numpy`, `scipy`, or `matplotlib` | Activate `.venv` and repeat the package-install command from the root. |
| `No such file or directory` | Check your current folder with `pwd`. Run the first analysis from `Temp_Stab`. |
| No plot window appears | With `MPLBACKEND=Agg`, open the saved PNG yourself. |
| `incomplete thermo block` | The supplied corrected logs pass completeness checks; inspect any new or edited input log for truncation. |

When you open a new terminal, return to the repository root and run
`source .venv/bin/activate` before using the Python scripts.

## Cite the research

If you use this work, please cite my paper with G. García, I. Arias-Camacho,
C. Espinoza, Byeong-Joo Lee, and E. Ramos-Moore:

A. Araya-Barr et al., **Second nearest neighbor modified embedded atom method
interatomic potentials for TiCₓN₁₋ₓ ternary systems**, *Computational Materials
Science* 231 (2024), 112615.
[Read the paper through its DOI](https://doi.org/10.1016/j.commatsci.2023.112615).

I exclude the publisher PDF, large atom trajectories, and compiled LAMMPS
programs from Git. I have not selected a reuse license yet. I keep the original
credits in files adapted from other work.

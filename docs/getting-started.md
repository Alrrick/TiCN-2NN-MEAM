# Plot the lattice parameter of titanium carbonitride at 300 K

This tutorial uses five saved simulations to plot the TiCₓN₁₋ₓ lattice
parameter at 300 K. The **lattice parameter** is the side length of the
repeating cubic cell. Fig. 2 of [the paper](https://doi.org/10.1016/j.commatsci.2023.112615)
compares the simulated values with published measurements and calculations.

The formula TiCₓN₁₋ₓ describes the proportions of titanium (Ti), carbon (C)
and nitrogen (N). Divide the number of carbon atoms by the total number of
carbon and nitrogen atoms to find `x`. TiC has `x = 1`, TiN has `x = 0`,
and equal amounts of carbon and nitrogen give `x = 0.5`.

**LAMMPS** simulated the atoms using the second nearest neighbor modified
embedded atom method (2NN MEAM). **Python** reads the saved logs and draws
the plot. This example runs without a local LAMMPS installation.

## Make the first plot

Install Git and Python 3.10 or newer, including Python’s `venv` and `pip` tools.
Open a Bash terminal on Linux, macOS or Windows through WSL. Run the commands
in order in the same terminal.

### 1. Download the repository

```bash
git clone https://github.com/Alrrick/TiCN-2NN-MEAM.git
cd TiCN-2NN-MEAM
```

`git clone` downloads the files. `cd` moves into the **repository root**,
the folder containing `TiCN.meam` and `pyproject.toml`.

### 2. Set up Python

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -c requirements-lock.txt -r requirements.txt
```

The first two commands create and activate a **virtual environment** named
`.venv`. It keeps the project’s Python packages together. The last command
requires internet access and installs `ticn-analysis` and its dependencies,
including NumPy for calculations and Matplotlib for plots.

### 3. Run the analysis

```bash
cd Temp_Stab
MPLBACKEND=Agg python analyze_stability.py
```

A log records what happened during a simulation. The script reads the logs
for five compositions and creates three files in `Temp_Stab`.

| New file | Contents |
| --- | --- |
| `lattice_parameter.png` | Lattice parameter versus carbon fraction |
| `results.txt` | The values used in the analysis |
| `provenance.json` | Input files, settings and software versions for this calculation |

Open the PNG with an image viewer and the text file with a text editor.
`MPLBACKEND=Agg` saves the plot without opening a plot window. To open an interactive plot on a
computer with a graphical display, run `python analyze_stability.py`.
Running this script again replaces these three files.

### 4. Read the output

The results file reports the lattice parameter `a` in ångströms (Å).
1 Å equals 0.0000000001 metres.

| Column in `results.txt` | Meaning |
| --- | --- |
| `x` | Carbon fraction, from 0 to 1 |
| `a` | Average lattice parameter in Å |
| `err_a` | Spread of the sampled lattice parameters |
| `en_pot` | Average total potential energy in electronvolts (eV) |
| `err_en_pot` | Spread of the sampled potential energies |

The file uses a decimal comma, so `4,33` means `4.33`. The `err_` columns
give **standard deviations**, which measure the spread of the samples.

Check the TiC row first. At 300 K, the saved log gives a mean lattice parameter of
**4.32617 Å**. The [run guide](reproduction.md#repeat-the-five-composition-analysis)
explains the sample selection. The [TiC calculation](research-data.md#follow-one-bulk-result)
traces the value to Table 5.

Read the graph from left to right. At 300 K, the average lattice parameter increases
from about 4.244 Å for TiN to 4.326 Å for TiC. The bars show the spread of
the samples. The straight line labelled “Reference” provides a comparison
with the simulated points.

## Choose which part of a simulation to study

The original analysis uses early rows from each log and leaves out the
last 50 picoseconds (ps) of simulated time. The `ticn-analyze` command
allows a different selection.

After step 3, return from `Temp_Stab` to the repository root.

```bash
cd ..
```

A log has separate tables for different stages of the run. Each table is
a **thermo block**. Try selecting the third block from the TiC log.

```bash
ticn-analyze bulk 'Temp_Stab/A-Ti(C1.0,N0.0)/temp_v1.log' \
  --block 3 --cells 8 8 8 --geometry cubic-bulk \
  --start 150 --output runs/bulk-tic.json
```

The example skips the first 150 rows of block 3 and keeps the rest.
Before choosing a range for a new study, check that the system has settled.

Open `runs/bulk-tic.json` in a text editor. JSON is a text format that pairs
names with values. Look for `lattice_mean_angstrom` and compare it with
the TiC point on the plot. The two calculations use different parts of the
run, so their averages can differ. To repeat the command, choose a new output
name or add `--overwrite` to replace the previous report.

See the [Python package guide](python-package.md) for bulk, surface, layer,
and legacy commands, the Python API, and development checks.

## If something goes wrong

| Message or problem | What to try |
| --- | --- |
| `python3: command not found` | Install Python 3.10 or newer, then open a new terminal. |
| `No module named venv` or an `ensurepip` error | Install the system’s Python venv support, then repeat step 2. |
| `No module named numpy` or `matplotlib` | Activate `.venv` and repeat the package-install command from the root. |
| `No such file or directory` | Check the current folder with `pwd`. Run the first analysis from `Temp_Stab`. |
| No plot window appears | With `MPLBACKEND=Agg`, open the saved PNG in an image viewer. |
| `incomplete thermo block` | Check that the simulation finished writing the log. |

In a new terminal, return to the repository root and run
`source .venv/bin/activate` before using the Python scripts.

[All guides](README.md) · [Repository guide](../README.md)

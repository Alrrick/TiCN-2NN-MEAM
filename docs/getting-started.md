# Plot the lattice parameter of titanium carbonitride at 300 K

One way we tested the Ti–C–N potential was to calculate the side length
of a repeating crystal cell at 300 K. I’ll show you how to plot this
length, called the **lattice parameter**, for the five compositions
in Fig. 2 of [our paper](https://doi.org/10.1016/j.commatsci.2023.112615).

Titanium carbonitride contains titanium (Ti), carbon (C), and nitrogen (N).
I write its composition as **TiCₓN₁₋ₓ**. To find `x`, divide the number of carbon
atoms by the total number of carbon and nitrogen atoms. For example, `x = 1` gives TiC, `x = 0` gives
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
I call the folder containing `TiCN.meam` and `pyproject.toml` the **repository root**.

### 2. Set up Python

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -c requirements-lock.txt -r requirements.txt
```

I use a **virtual environment**, named `.venv`, to keep this project's Python
packages together. The last line installs the local `ticn-analysis` package and its tested
dependencies, including NumPy for calculations and Matplotlib for plots. You need internet access for this step.

### 3. Run the analysis

```bash
cd Temp_Stab
MPLBACKEND=Agg python analyze_stability.py
```

A log records what happened during a simulation. The script reads the logs
for five compositions, prints the results and creates three files in `Temp_Stab`.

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

I used a decimal comma in this file, so `4,33` means `4.33`. The `err_` columns are
**standard deviations**, which describe how much the samples vary. They do not
measure the accuracy of the whole model.

For the saved TiC bulk log at 300 K, you should get `a` close to **4.32617 Å**. This is a
check that the saved-data analysis works. I explain how I chose the samples in the
[run guide](reproduction.md#repeat-my-five-composition-analysis). To see how
I used this value in Table 5, [follow the TiC calculation](research-data.md#follow-one-bulk-result).

Look at the two ends of the graph. TiN is on the left and TiC is on the
right. The points show how the average cell size changes with carbon content.
At 300 K the average grows from about 4.244 Å for TiN to 4.326 Å for TiC.
The bars show the spread of the samples. The line labelled “Reference” gives
you a straight line to compare with the points.

## Choose which part of a simulation to study

The first plot repeats my original analysis. It uses early rows from each
log and leaves out the last 50 picoseconds (ps) of simulated time. For a new study, I use `ticn-analyze`,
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

See the [Python package guide](python-package.md) for bulk, surface, layer,
and legacy commands, the Python API, and development checks.

## If something goes wrong

| Message or problem | What to try |
| --- | --- |
| `python3: command not found` | Install Python 3.10 or newer, then open a new terminal. |
| `No module named venv` or an `ensurepip` error | Install your system's Python venv support, then repeat step 2. |
| `No module named numpy` or `matplotlib` | Activate `.venv` and repeat the package-install command from the root. |
| `No such file or directory` | Check your current folder with `pwd`. Run the first analysis from `Temp_Stab`. |
| No plot window appears | With `MPLBACKEND=Agg`, open the saved PNG yourself. |
| `incomplete thermo block` | Check that your simulation finished writing the log. |

When you open a new terminal, return to the repository root and run
`source .venv/bin/activate` before using the Python scripts.

[All guides](README.md) · [Repository guide](../README.md)

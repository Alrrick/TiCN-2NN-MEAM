# Using the Ti–C–N potential and checking the paper’s results

I use the same [2NN MEAM parameters](../README.md#use-the-potential-in-lammps)
for TiC, TiN and the mixtures in between. To try the model in LAMMPS,
start with the [300 K TiC simulation](reproduction.md#run-a-bulk-tic-simulation-at-300-k).

If you have the paper open, use the [research data guide](research-data.md)
to trace a table entry back to its inputs. To explore the saved results
with Git and Python, [plot the lattice parameter](getting-started.md)
for the five compositions in Fig. 2.

| Goal | Guide |
| --- | --- |
| Install Python packages and plot the lattice parameter | [Getting started](getting-started.md) |
| Trace a published value to a log or worksheet | [Research data](research-data.md) |
| Run LAMMPS, examine a surface in OVITO or calculate stiffness | [Simulation and analysis steps](reproduction.md) |
| Select rows, calculate surface energy or call Python functions | [Python commands and examples](python-package.md) |
| Check the results after editing the code | [Validation](validation.md) |
| Design a study for another material | [Choosing a potential and testing a new system](other-materials.md) |

I start the commands in the repository root, the folder that contains
`TiCN.meam` and `pyproject.toml`. Keep each new simulation in its own
folder under `runs/` to preserve the saved logs.

[Repository guide](../README.md)

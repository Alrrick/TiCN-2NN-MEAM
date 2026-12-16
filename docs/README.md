# Using the Ti–C–N potential and checking the paper’s results

My coauthors and I used the same [2NN MEAM parameters](../README.md#use-the-potential-in-lammps)
for TiC, TiN and the three intermediate compositions. I organized these
guides around three ways you can use the repository.

- To follow a result in the paper, start with the [research data guide](research-data.md).
- To work with the saved logs, [plot the lattice parameter](getting-started.md) for the five compositions in Fig. 2. You only need Git and Python for this example.
- To run LAMMPS with the potential, start with the [300 K TiC simulation](reproduction.md#run-a-bulk-tic-simulation-at-300-k).

| Goal | Guide |
| --- | --- |
| Install Python packages and plot the lattice parameter | [Getting started](getting-started.md) |
| Trace a published value to a log or worksheet | [Research data](research-data.md) |
| Run LAMMPS, examine a surface in OVITO or calculate stiffness | [Simulation and analysis steps](reproduction.md) |
| Select rows, calculate surface energy or call Python functions | [Python commands and examples](python-package.md) |
| Check the results after editing the code | [Validation](validation.md) |
| Design a study for another material | [Choosing a potential and testing a new system](other-materials.md) |

I start each example in the repository root, the folder that contains
`TiCN.meam` and `pyproject.toml`. Keep each new simulation in its own
folder under `runs/` to preserve the saved logs.

[Repository guide](../README.md)

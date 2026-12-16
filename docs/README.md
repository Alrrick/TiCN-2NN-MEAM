# Guides for the TiCₓN₁₋ₓ study

If you have the paper open, start with the [research data guide](research-data.md).
If you want to try the code, [make your first plot](getting-started.md) from
the saved 300 K simulations. All you need for that example is Git and Python.

| Goal | Guide |
| --- | --- |
| Install Python packages and plot crystal size | [Getting started](getting-started.md) |
| Trace a published value to a log or worksheet | [Research data](research-data.md) |
| Run LAMMPS, examine a surface in OVITO or calculate stiffness | [Simulation and analysis steps](reproduction.md) |
| Select rows, calculate surface energy or call Python functions | [Python commands and examples](python-package.md) |
| Check the results after editing the code | [Validation](validation.md) |
| Design a study for another material | [Choosing a potential and testing a new system](other-materials.md) |

I start the commands in the repository root, the folder that contains
`TiCN.meam` and `pyproject.toml`. Keep each new simulation in its own
folder under `runs/` to preserve the saved logs.

[Repository guide](../README.md)

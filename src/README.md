# Python source

I put the calculations in one Python package, [ticn_analysis](ticn_analysis/README.md).
The scripts in the simulation folders and the `ticn-analyze` command use
the same functions. You can also import those functions into your own
Python program.

Follow the [installation steps](../docs/getting-started.md) from the
repository root, then run `ticn-analyze --help` to see the available
commands. In the [Python guide](../docs/python-package.md), I show how
to select readings from a TiC log and calculate the lattice parameter.

The [package settings](../pyproject.toml) define the dependencies and
command name. After editing the code, run the [tests](../tests/README.md).

[Repository guide](../README.md)

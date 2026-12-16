# Automatic checks on GitHub

I use the workflow in [python.yml](python.yml) to check the analysis on
Python 3.10 and 3.12 after each push or pull request. You can open a run
to see the results for each Python version.

Each job installs the package on Ubuntu, checks formatting and code with
Ruff, checks types with mypy and runs the tests against the saved data.
It then builds a wheel, an installable copy of the Python package.

[View the runs on GitHub](https://github.com/Alrrick/TiCN-2NN-MEAM/actions/workflows/python.yml)
or [repeat the checks locally](../../docs/python-package.md#for-contributors).
The [test guide](../../tests/README.md) explains which files each test reads.

[Project overview on GitHub](../README.md) · [Repository guide](../../README.md)

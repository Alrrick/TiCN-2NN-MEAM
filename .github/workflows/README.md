# Automatic checks on GitHub

The [Python workflow](python.yml) checks each push and pull request with
Python 3.10 and 3.12 on Ubuntu. Each job installs the analysis package,
checks the code and formatting with Ruff, checks types with mypy, runs
the tests against the saved data and builds a Python wheel.

[View the runs on GitHub](https://github.com/Alrrick/TiCN-2NN-MEAM/actions/workflows/python.yml)
or [repeat the checks locally](../../docs/python-package.md#for-contributors).
The [test guide](../../tests/README.md) explains which files each test reads.

[Project overview on GitHub](../README.md) · [Repository guide](../../README.md)

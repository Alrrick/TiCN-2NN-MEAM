# Where the data and scripts came from

These records trace each research file to its source and document how
the English scripts reproduce the original calculations. For a specific number in the paper,
start with the [worked examples](../docs/research-data.md).

| Record | How to use it |
| --- | --- |
| [File inventory](migration-manifest.json) | Find an original path, destination and SHA-256 checksum. A checksum identifies changes to a file’s contents. |
| [Transfer record](migration-completion.json) | Review the backup and file checks from the data transfer. |
| [Original scripts](original_scripts/README.md) | Compare the original calculations with the English scripts. |
| [Reference calculations](reference-generation.json) | Trace the values in the [test data](../tests/legacy_reference.json) to the original scripts. |
| [Workbook checks](workbook-audit.json) | Find the source file, worksheet and cell for each of 224 comparisons. |

The [validation guide](../docs/validation.md) shows how to run the tests.
The [workbook command](../docs/python-package.md#save-the-workbook-comparison)
reads the values stored in Excel and leaves the workbook unchanged.

[Repository guide](../README.md)

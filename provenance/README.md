# Where the data and scripts came from

I kept the original scripts and a record of each file so you can trace
the results back to the data we used in the paper. When I translated the
scripts into English, I checked the calculations against the original
outputs.

To follow a published value through the workbook, start with the
[worked examples](../docs/research-data.md). To check a particular file
or calculation, use the records below.

| Record | How to use it |
| --- | --- |
| [File inventory](migration-manifest.json) | Find an original path, destination and SHA-256 checksum. A checksum lets you verify a file’s contents. |
| [Transfer record](migration-completion.json) | Review the backup and file checks I made when organizing the data. |
| [Original scripts](original_scripts/README.md) | Compare the original calculations with the English scripts. |
| [Reference calculations](reference-generation.json) | Trace the values in the [test data](../tests/legacy_reference.json) to the original scripts. |
| [Workbook checks](workbook-audit.json) | Find the source file, worksheet and cell for each of 224 comparisons. |

The [validation guide](../docs/validation.md) shows how to run the tests.
The [workbook command](../docs/python-package.md#save-the-workbook-comparison)
reads the values stored in Excel and leaves the workbook unchanged.

[Repository guide](../README.md)

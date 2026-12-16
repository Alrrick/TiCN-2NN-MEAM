# Original analysis for bulk at 1 K

I saved my original script, [analizador_mk3.py.txt](analizador_mk3.py.txt), as text.
You can compare it with the English version, [analyze_stability.py](../../../Temp_Stab_1K/analyze_stability.py).

I joined the first 2 tables in each log and used `[150:-1]` to skip the
first 150 rows and the last row of the combined table.
See [the sampling code](../../../src/ticn_analysis/legacy.py) for the calculation.

To reproduce these results, follow the [instructions beside the data](../../../Temp_Stab_1K/README.md).
The [reference record](../../reference-generation.json) documents how I checked the results.

[Original scripts](../README.md) · [Repository guide](../../../README.md)

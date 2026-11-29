# User guide

Use [Quick start](QUICKSTART.md) for a complete local run. The shell entry points compose the following stages.

| Stage | Output or check |
| --- | --- |
| `prepare` | Extracts the declared upstream source and verifies the normalized content identity. Writes `prepared_source.json`. |
| `analyze` | Writes `results/records.json`, `results/summary.json`, and `results/exclusions.json` using the selected records. |
| `validate` | Checks source hashes, repeated unit IDs and paths, and consistency of the reported denominators and outcome cells. Writes a machine-readable report. |
| `render` | Writes the human-readable reconstruction report. |
| `verify` | Checks the observed frozen summary against the post-reconstruction regression receipt. |

`run_all` composes preparation, analysis, validation and rendering. `verify_all` checks the frozen summary, compiles Python modules and runs the unit tests. Exit 0 indicates success. Validation or receipt mismatch returns 2, incorrect wrapper arguments return 64, and other execution or preparation errors can return other nonzero statuses.

In the validation report, `raw_to_derived` counts unique source paths verified by hash over emitted records. A `FAIL` report lists issues with the affected identity, path or aggregate field.

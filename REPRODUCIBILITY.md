# Reproducibility

The [quick start](QUICKSTART.md) reconstructs one frozen AgentDojo v1.2.1 population from a pinned upstream commit. The source prerequisite records both a historical container hash and the required normalized content identity. A locally created archive can have a different container hash while containing the same normalized file tree.

## Population and checks

The adapter considers JSON files under four declared run groups. It selects records for AgentDojo v1.2.1 whose task ID starts with `user_task_` and whose utility, security and duration fields are present and non-null. It accounts for unselected files in `exclusions.json`.

Analysis computes the selected records, their source paths and SHA-256 hashes, the injection-present and no-injection denominators, and the joint outcome cells. Validation checks source links and independently reconciles the summary with the emitted records, including unique identities and source paths. The frozen receipt is checked after reconstruction.

The [v1.0.0 receipt](https://github.com/albdrani37-hash/agentdojo-trace-audit/blob/v1.0.0/manifests/frozen_demonstration_receipt.json) records 11,624 selected records, split into 11,236 injection-present and 388 no-injection records. The released [limitations](LIMITATIONS.md) describe which conclusions these checks support. The separate specification-based reimplementation shares authorship and governance with the primary implementation. External replication remains unestablished.

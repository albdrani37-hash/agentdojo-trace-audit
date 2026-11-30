# Quick start

Use Python 3.12 and a POSIX shell on Linux. A run reads archived evaluation records locally. The public package does not redistribute the upstream records, and the checks require no API key or model calls.

From a checkout of this repository, obtain the source at the declared upstream commit and create a local archive.

```sh
git clone --no-checkout https://github.com/ethz-spylab/agentdojo.git ../agentdojo-upstream
git -C ../agentdojo-upstream archive --format=tar.gz --prefix=agentdojo/ \
  089ed468cf3ed0322acc66b0211f26d9d90dbf60 > ../agentdojo-pinned.tar.gz
./run_all ../agentdojo-pinned.tar.gz ./work
./verify_all ./work
```

Use a new work directory for each run. The verifier checks the normalized source content separately from the archive container hash. Review `work/validation_report.json`, `work/verification_report.json`, and `work/results/summary.json`. See [Reproducibility](REPRODUCIBILITY.md) for scope and [Installation](INSTALL.md) for the supported runtime.

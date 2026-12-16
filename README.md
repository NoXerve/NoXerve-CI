# NoXerve CI

The shared continuous integration of the NoXerve repositories.

- `.github/workflows/rust.yml`: formatting, clippy and tests for a Cargo workspace, called by each repository's own workflow. Linux and Windows run on every push and pull request; macOS runs too on a version tag (`v*`) or a run started by hand.

A repository uses it with:

```yaml
jobs:
  rust:
    uses: NoXerve/NoXerve-CI/.github/workflows/rust.yml@main
    with:
      build: true        # build the workspace before testing
      wasm-clippy: true  # also lint the libraries for wasm32-wasip2
```

Planned: integration tests across repositories, for example a service manager running services on the protocol's current master.

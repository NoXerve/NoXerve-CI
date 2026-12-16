# NoXerve CI

The shared continuous integration of the NoXerve repositories.

- `.github/workflows/rust.yml`: formatting, clippy and tests for a Cargo workspace, called by each repository's own workflow. A public repository runs Linux, Windows and macOS on every push. A private one runs Linux and Windows on every push and pull request, and macOS too on a version tag (`v*`) or a run started by hand, because its minutes are paid and a macOS minute counts as ten.

This repository holds workflow definitions only, never code. A workflow called from here runs in the calling repository and is billed to it.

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

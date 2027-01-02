# NoXerve CI

The shared continuous integration of the NoXerve repositories.

- `.github/workflows/rust.yml`: formatting, clippy and tests for a Cargo workspace, called by each repository's own workflow. A public repository runs Linux, Windows and macOS on every push. A private one runs Linux and Windows on every push and pull request, and macOS too on a version tag (`v*`) or a run started by hand, because its minutes are paid and a macOS minute counts as ten.

With `shares: 3`, the Linux leg of the clippy and test job runs its tests in three shares side by side, by the msrv job's rule below, for a workspace whose tests outgrow one job's time. Windows and macOS run them all in one job, and the first share alone runs clippy and the doc tests. Both jobs run a share by one composite action, `.github/actions/test-share`, which `rust.yml` pins by commit, so a change to the rule is a new commit of the action and a new pin.

Two optional jobs run on Linux only:

- `msrv`: builds and tests the workspace with the Rust release that its `Cargo.toml` names in `rust-version` (as `1.97`, tested with `1.97.0`). It fails when `Cargo.toml` names none, or when the README's MSRV badge names another release, so the badge always states a minimum that CI checks. The tests run in three shares side by side, each building the test programs and running every third test by its exact name, so no share takes as long as one run of them all.
- `coverage`: runs the tests under [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) and uploads the report, as lcov and HTML, as the run's `coverage-<run number>` artifact, with the share of lines covered in the run's summary. It needs no outside service. It publishes no badge: a badge that shields.io reads needs a public repository and write access to it, which NoXerve's own CI has (see its `ci.yml`).

This repository holds workflow definitions only, never code. A workflow called from here runs in the calling repository and is billed to it.

- `.github/workflows/private.yml`: the same checks for a private NoXerve repository, run here on Linux, Windows and macOS, started by hand with the repository and a commit. It checks the commit out with a read-only token kept in this repository's secrets. It keeps no cache and uploads nothing, but its logs are public like every log here, so a failing build shows the lines it quotes.

A repository uses it with:

```yaml
jobs:
  rust:
    uses: NoXerve/NoXerve-CI/.github/workflows/rust.yml@main
    with:
      build: true        # build the workspace before testing
      msrv: true         # also build and test with Cargo.toml's rust-version
      coverage: true     # also measure test coverage and upload the report
```

Every workspace declares, in its `Cargo.toml`, the crates that build for wasm32-wasip2, and the `wasm` job lints exactly those, each alone with all its targets:

```toml
[workspace.metadata.noxerve]
wasm-crates = ["a-core", "b-core"]
```

A workspace with no such crate writes `wasm-crates = []`, and runs no wasm step. A missing list, or a name that is no crate of the workspace, fails the job. The whole workspace is never linted for the target.

The README badges that go with it are in NoXerve's [style guide](https://github.com/NoXerve/NoXerve/blob/master/docs/style.md#badges).

Planned: integration tests across repositories, for example a service manager running services on the protocol's current master.

# Firefox patches

`firefox.patch` applies to the revision in `upstream.lock`. Run `npm run prepare:firefox` to apply it in a separate worktree and copy in the shared transport modules. The Chromium reference checkout and upstream lockfile stay intact. The prepared worktree uses `package-lock.firefox.json` for the reviewed dependency graph. Its Firefox builds write dependency inventories beside the build directory, outside the XPI.

Release versions are derived from the root package metadata and build-input fingerprint. The build sets the packaged manifest and bundled UI version; successful GitHub builds publish matching package metadata, README download information and a changelog entry. Documentation-only commits do not trigger a new version.

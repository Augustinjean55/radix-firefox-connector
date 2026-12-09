# Development roadmap

The current target is an unsigned Firefox desktop extension for Stokenet only. The source is built from the revision recorded in upstream.lock, with changes maintained as a separate patch.

## Milestones

- [x] Pinned upstream source and license.
- [x] Firefox background runtime, WebRTC and browser messaging port.
- [x] Stokenet validation and direct Ledger rejection.
- [x] Automated build, XPI artifact, version and verified download publication.
- [x] Mobile account-list protocol compatibility and automated persistence regression tests.
- [x] Maintainer confirmation of account display in Firefox 0.1.18.
- [ ] Live multi-wallet, account rename and reconnect verification.
- [ ] Design and test optional local USB/Ledger bridge, including emulator and physical hardware verification; not implemented.
- [ ] Complete documented live wallet and browser test matrix.
- [ ] Independent security assessment and remediation.
- [ ] Public distribution licensing and branding review.
- [ ] Mozilla signing and review.
- [ ] Evaluate Mainnet support only after release gates are satisfied.

See [architecture](docs/ARCHITECTURE.md), [testing](docs/TESTING.md) and [security](SECURITY.md).

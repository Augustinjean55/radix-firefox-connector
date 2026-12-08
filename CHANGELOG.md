# Changelog

## 0.1.15 — 2026-12-08

Initial Firefox Stokenet test release.

- Firefox-compatible connector based on the upstream Radix Wallet Connector, preserving the original pairing interface.
- Stokenet-only request validation and WebRTC transport adaptations; direct Ledger access is not supported.
- Native toolbar launcher with connector window reuse, origin validation and actionable retry controls.
- Red Stokenet Test label and streamlined pairing interface.
- Automated build, tests, package validation and README download-link updates through GitHub Actions.

Unsigned test build for Stokenet only. Independent security review is pending. See [SECURITY.md](SECURITY.md) for limitations.

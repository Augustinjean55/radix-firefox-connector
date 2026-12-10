# Changelog

## 0.1.20 — 2026-12-10

- Automated Stokenet test release from [source 22ffb47](https://github.com/Augustinjean55/radix-firefox-connector/commit/22ffb47e262b0264551139fdc7bc75a5b1c20491).
- [Successful build](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48548173375).

## 0.1.19 — 2026-12-10

- Introduced a separate unsupported-network warning window (subsequently reverted by maintainer request).
- Automated Stokenet test release from [source e7bf76d](https://github.com/Augustinjean55/radix-firefox-connector/commit/e7bf76d3c966fea3119a1499f0c516478436bb69).
- [Successful build](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48546092865).

## 0.1.18 — 2026-12-09

- Automated Stokenet test release from [source 1f0123c](https://github.com/Augustinjean55/radix-firefox-connector/commit/1f0123c1b73e2d2ea5309f55a4a2e97679b62129).
- [Successful build](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48275760997).
- Accept unsolicited mobile wallet account lists without an interaction ID, matching the Android and iOS protocols.
- Added 11 regression tests for account message validation and multi-wallet persistence.
- Maintainer confirmed account display works in Firefox on December 9, 2026.

## 0.1.17 — 2026-12-09

- Automated Stokenet test release from [source 364b9ee](https://github.com/Augustinjean55/radix-firefox-connector/commit/364b9eeb158cf20bb68d0624c29e8ed795623846).
- [Successful build](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48274064716).
- Serialize wallet storage changes, await account persistence and avoid unnecessary WebRTC resets when the connection password is unchanged.

## 0.1.16 — 2026-12-09

- Automated Stokenet test release from [source c0ede44](https://github.com/Augustinjean55/radix-firefox-connector/commit/c0ede4464d4aea87adf38a2a60f19eb27f373871).
- [Successful build](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48271722665).

- Keep the Firefox pairing window open for wallet naming and account review.

## 0.1.15 — 2026-12-08

Initial Firefox Stokenet test release.

- Firefox-compatible connector based on the upstream Radix Wallet Connector, preserving the original pairing interface.
- Stokenet-only request validation and WebRTC transport adaptations; direct Ledger access is not supported.
- Native toolbar launcher with connector window reuse, origin validation and actionable retry controls.
- Red Stokenet Test label and streamlined pairing interface.
- Automated build, tests, package validation and README download-link updates through GitHub Actions.

Unsigned test build for Stokenet only. Independent security review is pending. See [SECURITY.md](SECURITY.md) for limitations.

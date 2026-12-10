# Radix Firefox Connector

[![Firefox Stokenet build](https://github.com/Augustinjean55/radix-firefox-connector/actions/workflows/firefox-build.yml/badge.svg)](https://github.com/Augustinjean55/radix-firefox-connector/actions/workflows/firefox-build.yml)

An independent Firefox desktop port of the Radix Wallet Connector, using the existing Radix mobile wallet and its pairing protocol. No Chromium browser is required.

<!-- build-version:start -->
**Latest successful build: 0.1.19 · Stokenet only · Unsigned**
<!-- build-version:end -->
<!-- build-source:9f0a5aa5664a0a19832e7c0441ad47f76549497aece387a542121c451af4d13e -->

## Features

- QR pairing with the Radix mobile wallet.
- Original connector interface, including linked wallets, expandable account lists and wallet management.
- Mobile wallet account-list compatibility (Android and iOS message formats), with separate per-wallet storage.
- Firefox-specific background communication and WebRTC compatibility.
- Stokenet account requests and transaction interactions.
- Visible Wrong Network warning for unsupported dApp networks; Mainnet remains blocked.
- Desktop notifications and a dedicated connector window.

Mainnet and direct Ledger support are intentionally disabled. Live interoperability is still being validated; this is not a production wallet extension.

## Download and install

<!-- build-download:start -->
1. [Download version 0.1.19](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48546092865/artifacts/16403994452) or open the [successful build](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48546092865). See the [build history](https://github.com/Augustinjean55/radix-firefox-connector/actions/workflows/firefox-build.yml) for other builds.
<!-- build-download:end -->
2. Download `radix-firefox-connector-stokenet` under **Artifacts** and extract the ZIP.
3. In Firefox 128 or later, open `about:debugging#/runtime/this-firefox`.
4. Select **Load Temporary Add-on** and choose the extracted XPI.
5. Open the connector from the Extensions menu. Scan the QR code using a separate Stokenet test wallet with the default Radix signaling profile.

Temporary installation ends when Firefox restarts. GitHub artifacts require repository access and expire after 14 days. The extension is not listed on Mozilla Add-ons.

## Development

Requires Node.js 22.12 or newer (LTS), npm, Git, Bash and Python 3.

```sh
npm ci
npm run prepare:upstream
npm run prepare:firefox
npm ci --prefix .work/firefox
npm test
npm run test:upstream
npm run build:firefox
```

The unsigned package is written to `dist/radix-firefox-connector-stokenet.xpi`. The build uses a pinned upstream revision and a separate Firefox worktree.

With Firefox and GeckoDriver installed, run the browser smoke test:

```sh
python3 tests/firefox-smoke.py dist/radix-firefox-connector-stokenet.xpi
```

## Project documentation

- [Changelog](CHANGELOG.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Message routing](docs/MESSAGE_ROUTING.md)
- [Transport status](docs/TRANSPORT_STATUS.md)
- [Development roadmap](FIREFOX_PORT_PLAN.md)
- [Test checklist](docs/TESTING.md)
- [Dependency audit](docs/DEPENDENCY_AUDIT.md)
- [Security and vulnerability reporting](SECURITY.md)
- [Contribution guide](CONTRIBUTING.md)
- [Upstream attribution and modifications](NOTICE.md)

## Status and attribution

The maintainer confirmed working wallet account display in Firefox with version 0.1.18 on December 9, 2026. Automated account-list and multi-wallet persistence tests pass; live multi-wallet, authorization, transaction and reconnection scenarios still require documented testing.

The download above points to a successful automated test and package build. A successful build is not an independent security audit. Live mobile-wallet authorization, confirmed and rejected Stokenet transactions, and reconnection still require documented validation. Use test assets only.

Based on the [Radix Wallet Connector source](https://github.com/radixdlt/connector-extension), pinned in [upstream.lock](upstream.lock). The upstream modified Apache license is preserved in [LICENSE](LICENSE). This project is independent and is not affiliated with or endorsed by Radix. Public distribution requires review of licensing, branding and third-party notices.

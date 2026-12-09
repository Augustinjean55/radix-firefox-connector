# Stokenet test checklist

Use a separate test wallet and test assets only. Record the extension version, Firefox version and operating system.

## Automated checks

The current successful [GitHub Actions build](../README.md#download-and-install) completes the local unit suite, upstream suite, TypeScript build and package validation. The [0.1.18 build](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48275760997) passed the nine root unit tests and all 16 upstream test files, including 11 new account-list and multi-wallet persistence tests. The browser smoke script is available separately and is not executed by the build workflow.

## Manual checks

- [ ] Install the unsigned XPI temporarily in Firefox.
- [ ] Open from the extension menu repeatedly; check window focus and duplicate prevention.
- [x] Pair a mobile wallet and display its linked wallet card (maintainer report).
- [x] Display the wallet account list in Firefox 0.1.18 (maintainer report, December 9, 2026).
- [ ] Record the device, mobile wallet OS/version and Firefox version for the live account-display test.
- [ ] Verify expand/collapse, address copying and account updates on real mobile wallets.
- [ ] Authorize an account from a Stokenet dApp.
- [ ] Confirm a test transaction and verify its result.
- [ ] Reject a test transaction and verify its result.
- [ ] Rename, unlink and relink a wallet.
- [ ] Reinstall the temporary extension after Firefox restart and check reconnect behavior.
- [ ] Verify Mainnet and direct Ledger requests remain rejected.
- [ ] Verify multiple tabs and wallets, including cancellation and wrong-origin cases.

The maintainer confirmed working account display in version 0.1.18; a complete recorded end-to-end test matrix is not yet available. Automated multi-wallet persistence does not establish live multi-wallet interoperability. Independent security validation remains pending.

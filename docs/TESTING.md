# Stokenet test checklist

Use a separate test wallet and test assets only. Record the extension version, Firefox version and operating system.

## Automated checks

The 0.1.7 [GitHub Actions run](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48141493682) completed the local unit suite, upstream suite, TypeScript build and package validation successfully. The browser smoke script is available separately; this Actions run did not execute it.

## Manual checks

- [ ] Install the unsigned XPI temporarily in Firefox.
- [ ] Open from the extension menu repeatedly; check window focus and duplicate prevention.
- [ ] Pair a separate mobile Stokenet wallet.
- [ ] Authorize an account from a Stokenet dApp.
- [ ] Confirm a test transaction and verify its result.
- [ ] Reject a test transaction and verify its result.
- [ ] Rename, unlink and relink a wallet.
- [ ] Reinstall the temporary extension after Firefox restart and check reconnect behavior.
- [ ] Verify Mainnet and direct Ledger requests remain rejected.
- [ ] Verify multiple tabs and wallets, including cancellation and wrong-origin cases.

The maintainer has reported that the plugin works; a recorded end-to-end test matrix is not yet available. Independent security validation remains pending.

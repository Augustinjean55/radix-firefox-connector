# Firefox dependency audit

## Results

The December 8, 2026 baseline used `npm audit --omit=dev` on the original prepared source. It reported 78 package findings, including transitive findings and six critical entries. The reviewed Firefox lockfile reports zero production findings. A full audit identifies 23 development findings, with zero critical, nine high, eleven moderate and three low. The remaining affected package paths are absent from both Firefox bundles.

The review compares the original and updated audit package paths with the Rollup module inventories for the extension pages and content script. An inventory shows which package modules contributed code to a bundle. Independent security validation and complete live Stokenet transaction testing remain pending.

The Radix WebRTC, schema, dApp toolkit and gateway SDK tarballs retain their pinned versions and integrity hashes. The updates patch Valibot, Zod, tRPC, React Router and UUID. Firefox keeps Stokenet network validation with the default Radix Wallet signaling profile, and Ledger remains disabled.

## Critical baseline findings

| Package | Disposition |
| --- | --- |
| `cipher-base` | Updated to 1.0.7 in the developer signing dependency chain. |
| `cross-spawn` | Removed the mobile and upstream publishing paths and pinned remaining build tooling to 7.1.1. |
| `elliptic` | Moved developer signing dependencies out of the production graph and updated to 6.6.1. One low-severity advisory remains in developer tooling. |
| `fast-xml-parser` | Removed with the unused React Native iOS tooling. |
| `sha.js` | Updated to 2.4.12 in the developer signing dependency chain. |
| `shell-quote` | Removed with the unused React Native tooling. |

## All 78 baseline findings

| Package | Baseline severity | In baseline XPI | Reviewed disposition |
| --- | --- | --- | --- |
| `@babel/core` | low | No | Remaining low development finding. Absent from XPI. |
| `@expo/cli` | high | No | Removed from the prepared dependency graph. |
| `@expo/config-plugins` | moderate | No | Removed from the prepared dependency graph. |
| `@expo/fingerprint` | moderate | No | Removed from the prepared dependency graph. |
| `@expo/metro` | high | No | Removed from the prepared dependency graph. |
| `@expo/metro-config` | high | No | Removed from the prepared dependency graph. |
| `@jest/transform` | moderate | No | Removed from the prepared dependency graph. |
| `@radixdlt/radix-connect-schemas` | high | No | Cleared in the reviewed audit. |
| `@radixdlt/radix-connect-webrtc` | high | Yes | Cleared in the reviewed audit. |
| `@radixdlt/radix-dapp-toolkit` | high | Yes | Cleared in the reviewed audit. |
| `@react-native-community/cli` | high | No | Removed from the prepared dependency graph. |
| `@react-native-community/cli-config` | moderate | No | Removed from the prepared dependency graph. |
| `@react-native-community/cli-doctor` | high | No | Removed from the prepared dependency graph. |
| `@react-native-community/cli-hermes` | high | No | Removed from the prepared dependency graph. |
| `@react-native-community/cli-platform-android` | moderate | No | Removed from the prepared dependency graph. |
| `@react-native-community/cli-platform-ios` | moderate | No | Removed from the prepared dependency graph. |
| `@react-native-community/cli-plugin-metro` | high | No | Removed from the prepared dependency graph. |
| `@react-native/babel-plugin-codegen` | moderate | No | Removed from the prepared dependency graph. |
| `@react-native/babel-preset` | moderate | No | Removed from the prepared dependency graph. |
| `@react-native/codegen` | moderate | No | Removed from the prepared dependency graph. |
| `@react-native/community-cli-plugin` | moderate | No | Removed from the prepared dependency graph. |
| `@react-native/dev-middleware` | moderate | No | Removed from the prepared dependency graph. |
| `@remix-run/router` | high | Yes | Removed from the prepared dependency graph. |
| `@trpc/client` | high | Yes | Cleared in the reviewed audit. |
| `@trpc/server` | high | Yes | Cleared in the reviewed audit. |
| `@xmldom/xmldom` | high | No | Removed from the prepared dependency graph. |
| `babel-jest` | moderate | No | Removed from the prepared dependency graph. |
| `babel-plugin-istanbul` | moderate | No | Removed from the prepared dependency graph. |
| `babel-preset-expo` | moderate | No | Removed from the prepared dependency graph. |
| `base-x` | high | No | Remaining high development finding. Absent from XPI. |
| `baseline-browser-mapping` | moderate | No | Remaining moderate development finding. Absent from XPI. |
| `bn.js` | moderate | No | Remaining moderate development finding. Absent from XPI. |
| `brace-expansion` | high | No | Remaining high development finding. Absent from XPI. |
| `braces` | high | No | Cleared in the reviewed audit. |
| `browserslist` | high | No | Remaining high development finding. Absent from XPI. |
| `chromium-edge-launcher` | moderate | No | Removed from the prepared dependency graph. |
| `cipher-base` | critical | No | Updated to 1.0.7 in the developer signing dependency chain. |
| `compression` | high | No | Removed from the prepared dependency graph. |
| `cross-spawn` | critical | No | Removed the mobile and upstream publishing paths and pinned remaining build tooling to 7.1.1. |
| `elliptic` | critical | No | Moved developer signing dependencies out of the production graph and updated to 6.6.1. One low-severity advisory remains in developer tooling. |
| `expo` | high | No | Removed from the prepared dependency graph. |
| `fast-loops` | high | No | Removed from the prepared dependency graph. |
| `fast-xml-parser` | critical | No | Removed with the unused React Native iOS tooling. |
| `glob` | moderate | No | Remaining moderate development finding. Absent from XPI. |
| `image-size` | high | No | Removed from the prepared dependency graph. |
| `ip` | high | No | Removed from the prepared dependency graph. |
| `joi` | high | No | Removed from the prepared dependency graph. |
| `js-cookie` | high | No | Removed from the prepared dependency graph. |
| `js-yaml` | high | No | Remaining high development finding. Absent from XPI. |
| `metro` | high | No | Removed from the prepared dependency graph. |
| `metro-cache` | moderate | No | Removed from the prepared dependency graph. |
| `metro-config` | high | No | Removed from the prepared dependency graph. |
| `metro-transform-worker` | high | No | Removed from the prepared dependency graph. |
| `micromatch` | moderate | No | Cleared in the reviewed audit. |
| `min-document` | low | No | Cleared in the reviewed audit. |
| `minimatch` | high | No | Remaining high development finding. Absent from XPI. |
| `nanoid` | high | No | Cleared in the reviewed audit. |
| `node-forge` | high | No | Removed from the prepared dependency graph. |
| `on-headers` | low | No | Removed from the prepared dependency graph. |
| `picomatch` | high | No | Cleared in the reviewed audit. |
| `postcss` | high | No | Cleared in the reviewed audit. |
| `react-native` | moderate | No | Removed from the prepared dependency graph. |
| `react-router` | high | Yes | Cleared in the reviewed audit. |
| `react-router-dom` | high | Yes | Cleared in the reviewed audit. |
| `react-use` | high | No | Removed from the prepared dependency graph. |
| `rimraf` | moderate | No | Remaining moderate development finding. Absent from XPI. |
| `sha.js` | critical | No | Updated to 2.4.12 in the developer signing dependency chain. |
| `shell-quote` | critical | No | Removed with the unused React Native tooling. |
| `source-map-js` | high | No | Cleared in the reviewed audit. |
| `terser` | moderate | No | Removed from the prepared dependency graph. |
| `test-exclude` | moderate | No | Removed from the prepared dependency graph. |
| `tiny-secp256k1` | high | No | Remaining high development finding. Absent from XPI. |
| `uuid` | moderate | Yes | Cleared in the reviewed audit. |
| `valibot` | high | Yes | Cleared in the reviewed audit. |
| `ws` | high | No | Removed from the prepared dependency graph. |
| `xcode` | moderate | No | Removed from the prepared dependency graph. |
| `yaml` | moderate | No | Cleared in the reviewed audit. |
| `zod` | high | Yes | Cleared in the reviewed audit. |

## Latest recorded manual audit

The December 9, 2026 [GitHub Actions audit](https://github.com/Augustinjean55/radix-firefox-connector/actions/runs/48247513072) confirmed zero production findings in both the root and prepared Firefox dependency graphs; the full Firefox audit reported 23 findings (0 critical, 9 high, 11 moderate, 3 low). This is a dated result, not a new audit of version 0.1.18. No new dependency versions were introduced by the account-list fix. Development findings still warrant review for build-time and supply-chain risk.

## Recheck

Run [Dependency Security Audit](https://github.com/Augustinjean55/radix-firefox-connector/actions/workflows/dependency-audit.yml) manually via Run workflow. JSON reports are retained for 30 days. The audit is independent of the Firefox build; no scheduled audit, automatic dependency fixes or mandatory audit gate are configured.

After preparing the Firefox worktree and running the build, audit its dependency graph and compare the reported package paths with `dependency-inventory-firefox.json` and `dependency-inventory-firefox-content.json` in that worktree.

```sh
npm audit --prefix .work/firefox --omit=dev
npm audit --prefix .work/firefox
```

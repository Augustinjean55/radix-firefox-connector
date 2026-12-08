# Changelog

## 0.1.15 — 2026-12-08

- Highlight the Stokenet Test label in red and add spacing before the pairing instructions.

## 0.1.14 — 2026-12-08

- Simplify extension name and remove temporary window diagnostics after successful toolbar testing.
- Remove routine launcher status text; retain actionable failure and retry controls.
- Preserve the native launcher and Stokenet restrictions.

## 0.1.13 — 2026-12-08

- Use a native Firefox toolbar launcher to request the existing standalone connector window without relying on browserAction.onClicked.
- Validate the launcher message against the extension origin and exact launcher URL.
- Retain lifecycle diagnostics for manual verification.

Manual toolbar verification pending.

## 0.1.12 — 2026-12-08

- Add temporary toolbar and popup lifecycle diagnostics to investigate intermittent opening on Firefox.
- Log only window identifiers, states and lifecycle events in the new diagnostic messages; no wallet or pairing data.

Manual diagnosis pending.

## 0.1.11 — 2026-12-08

- Shorten extension description and native window title.
- Open directly from the toolbar click and retry window focus after menu dismissal.
- Log focus failures without wallet data.

Manual toolbar verification pending.

## 0.1.10 — 2026-12-08

- Defer toolbar window focus until Firefox has dismissed its menu.
- Prevent account refreshes from closing the connector; scope automatic closure to the linked window.
- Cancel pending automatic closure on explicit toolbar clicks.

Manual toolbar verification pending.

## 0.1.9 — 2026-12-08

- Restore minimized connector windows and focus after tab activation.
- Use the toolbar tab's browser window for placement; fall back to default placement if necessary.
- Recover from stale popup references.

Practical Firefox toolbar verification pending.

## 0.1.8 — 2026-12-08

- Align new connector windows to the upper-right edge of the last focused normal browser window, matching the upstream Chrome placement.
- Preserve Firefox window reuse and Stokenet-only restrictions.

Build and practical browser verification pending.

## 0.1.7 — 2026-12-08

- Unified toolbar and dApp connector window opening.
- Reuse and focus an existing connector window instead of creating duplicates.
- Restored the upstream pairing interface with a short Stokenet Test label.
- Added automated build and package validation through GitHub Actions.

Unsigned Stokenet test build; browser window behavior requires further practical verification.

## Earlier test builds

Initial Firefox runtime port, Stokenet request validation, WebRTC negotiation adjustments, Ledger rejection, dependency review and automated tests. See [commit history](https://github.com/Augustinjean55/radix-firefox-connector/commits/main/) for individual changes.

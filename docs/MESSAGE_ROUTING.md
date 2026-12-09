# Runtime message routing

Upstream baseline is pinned by upstream.lock. Firefox uses a persistent extension-owned background document and a targeted internal transport for background and offscreen peers. Runtime messages do not automatically loop back to the sending context, so internal confirmations use the explicit peer transport. Public dApp requests are routed through a dedicated validated browser ingress, not through arbitrary internal tRPC ports.

## Current implementation

- Internal message IDs and confirmations are preserved with bounded confirmation waits. Browser tab and origin metadata are derived from the sender rather than trusted from dApp input.
- Options, session routing and persisted wallet connections are initialized before handling dApp requests.
- Wallet-specific connection clients route account snapshots to the background storage handler. Android and iOS snapshots can omit interactionId; the internal envelope still has a separate message ID. Account field types remain validated.
- Connection-map mutations are serialized across Firefox extension contexts. Account updates are acknowledged after persistence and unknown wallets are rejected. Unchanged connection passwords do not trigger unnecessary resets.
- Stokenet interaction checks, replay rejection and cancellation binding remain active. Ledger requests return the unsupported error format; no hardware or substitute signing flow is enabled.
- The pairing window stays open for wallet naming and account review.

## Verification

Version 0.1.18 includes protocol and multi-wallet persistence regression tests. The maintainer confirmed working account display. Live multi-wallet routing, transaction authorization and browser-restart recovery require further documented verification. See [architecture](ARCHITECTURE.md) and [testing](TESTING.md).

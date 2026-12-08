# Runtime port design — review required

Upstream baseline is pinned by upstream.lock.

The Chromium service worker and offscreen document currently exchange runtime messages and tRPC requests. Firefox cannot be supported merely by replacing the manifest. In particular, runtime messages do not automatically loop back to the sending extension context; putting both clients in the same document without a transport adapter would break confirmations. The two tRPC handlers also require explicit routing so a port is not accidentally accepted by both.

## Required changes before enabling a build
- Introduce a targeted internal transport for background/offscreen peers, preserving message IDs, confirmations, tab ID and sender metadata. Keep content-script messages separate; do not trust a caller-provided origin or tab ID as browser metadata.
- Route tRPC ports to exactly one handler. Preserve public/internal procedure boundaries and reject unexpected callers.
- Initialize options and session data before connecting wallets; test recovery from event-page suspension and browser restart.
- Do not use a hidden tab or artificial keepalive to evade browser lifecycle policy. Evaluate supported event-page lifecycle and reconnect behavior.
- Return a protocol-compatible Ledger error for recognized hardware requests; never open a hardware-signing flow in the Firefox build or substitute software signing.
- Maintain existing cryptography, pairing, queues, session binding and dApp response routing. Audit inherited behavior separately.

The experimental manifest generator is deliberately not a release build. The Chrome-specific CRXJS bundler may require replacement or postprocessing. No runtime patch has been made yet.

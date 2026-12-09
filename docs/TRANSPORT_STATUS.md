# Internal transport

The Firefox background document wires the repository's peer transport and MessageClient adapter to the upstream background and connection handlers. Each internal endpoint authenticates the message source, clones the message and delivers asynchronously to the opposite endpoint. The wallet engine fans out applicable messages to the existing per-wallet clients. Browser ingress validates sender metadata before dispatch and does not expose peer capabilities to dApps.

In version 0.1.18, account snapshots without an interaction ID are accepted in accordance with mobile wallet message formats. The internal confirmation ID is independent of the wallet payload. Account persistence completes before confirmation and writes are serialized; unchanged connection passwords do not reset the peer. The maintainer confirmed live account display, but full live multi-wallet and transaction routing still need testing.

See [architecture](ARCHITECTURE.md) for the Firefox test target and remaining verification.

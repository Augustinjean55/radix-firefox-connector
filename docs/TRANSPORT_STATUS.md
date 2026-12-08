# Internal transport

The Firefox background document wires the repository's peer transport and MessageClient adapter to the upstream background and connection handlers. Each internal endpoint authenticates the message source, clones the message and delivers asynchronously to the opposite endpoint. The wallet engine fans out applicable messages to the existing per-wallet clients. Browser ingress validates sender metadata before dispatch and does not expose peer capabilities to dApps.

See [architecture](ARCHITECTURE.md) for the Firefox test target and remaining verification.

# Security policy

## Supported builds

Only the current unsigned Stokenet test build is supported for development testing. Mainnet is disabled. Never use a production wallet or real assets for testing.

## Reporting vulnerabilities

Use GitHub's private vulnerability reporting feature if enabled. Otherwise contact the repository maintainer privately to arrange a secure reporting channel. Do not publish exploitable details in public issues.

Include the version, Firefox version, affected component, reproduction steps and impact. Remove pairing passwords, account details, secrets and personal information from logs and screenshots.

## Current test status

Version 0.1.18 includes account-list protocol and multi-wallet persistence tests, and the maintainer confirmed live account display. This is not a completed interoperability or security assessment. The dependency audit is manually triggered; alerts should be evaluated separately, including development and build-time risks.

## Release gates

Independent security review, live Stokenet interoperability, dependency and build review, licensing and branding clearance, and Mozilla signing/review are required before public production distribution. A dependency audit with zero production findings is not a guarantee of security.

See [dependency audit](docs/DEPENDENCY_AUDIT.md) and [test checklist](docs/TESTING.md).

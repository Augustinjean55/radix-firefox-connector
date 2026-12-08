# Security policy

## Supported builds

Only the current unsigned Stokenet test build is supported for development testing. Mainnet is disabled. Never use a production wallet or real assets for testing.

## Reporting vulnerabilities

Use GitHub's private vulnerability reporting feature if enabled. Otherwise contact the repository maintainer privately to arrange a secure reporting channel. Do not publish exploitable details in public issues.

Include the version, Firefox version, affected component, reproduction steps and impact. Remove pairing passwords, account details, secrets and personal information from logs and screenshots.

## Release gates

Independent security review, live Stokenet interoperability, dependency and build review, licensing and branding clearance, and Mozilla signing/review are required before public production distribution. A dependency audit with zero production findings is not a guarantee of security.

See [dependency audit](docs/DEPENDENCY_AUDIT.md) and [test checklist](docs/TESTING.md).

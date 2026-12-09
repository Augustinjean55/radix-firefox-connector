# Contributing

Keep changes focused and preserve the pinned upstream protocol and license. Use a separate branch and provide a clear description of the change and its tests.

Run the unit tests, upstream tests and Firefox package build as documented in the README. For changes to wallet communication or browser behavior, include relevant Firefox smoke tests and Stokenet reproduction steps.

Never commit wallet secrets, pairing passwords, private logs, credentials or generated dependency directories. Keep Mainnet disabled in test builds. Report vulnerabilities privately as described in SECURITY.md.

Do not modify upstream attribution or distribute Radix marks without appropriate permission.

The Firefox build automatically versions and publishes successful source updates. Documentation-only changes do not increment the version. Run the separate Dependency Security Audit manually when dependency changes or release preparation warrant a new review. Do not treat a successful build or dependency audit as a security assessment.

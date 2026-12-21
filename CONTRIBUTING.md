# Contributing

The project is a local, deterministic evidence-validation prototype. Contributions that strengthen traceability, safe uncertainty, reproducibility, and the public documentation are welcome.

## Before opening a pull request

1. Use Python 3.10 or newer in a clean environment.
2. Run `python3 scripts/verify.py` (both test suites and offline examples).
3. Read [the JSON format](docs/FORMAT.md) and preserve the trusted-policy boundary.
4. Confirm the case input data remains unchanged and cite the tests that cover your change.
5. For new claim types, add both supporting and contradictory or insufficient-evidence fixtures. A missing evidence ID must never become a supported claim.

Do not submit real incident files, secrets, private logs, executable malware, or personal information. Use minimal synthetic fixtures and clearly identify their provenance. Follow the MIT license and keep historical demo claims distinct from actual current validation.

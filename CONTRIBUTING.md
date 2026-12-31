# Contributing

- Open an issue describing problem, scope and threat model.
- Do not include secrets, customer data or unapproved network targets.
- Keep changes small and include tests.
- Security-sensitive changes must document identity, tenant scope, permissions, audit and failure behaviour.
- Never add AI-generated shell execution or silent network changes.
- Run `pytest` and `ruff check .` before pull requests.
- Update architecture and trust-boundary docs when contracts change.

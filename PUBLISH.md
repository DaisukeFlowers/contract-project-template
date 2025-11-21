## Publishing a Contract

When you are ready to request catalog inclusion and/or audit:

1. Ensure `metadata.yaml` is valid: `python -m venv .venv && .venv/bin/pip install -r requirements.txt && .venv/bin/python scripts/validate_metadata.py`
2. Add test coverage and CI checks in `.github/workflows`.
3. Open a PR in the `pact-contract-catalog` repository and include the contract repository link and audit status.
4. Once catalog maintainers approve and CI passes, request audit in the relevant process defined in the organization's `SECURITY.md`.

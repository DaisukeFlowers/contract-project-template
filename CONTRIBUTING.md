## Contributing a Contract

Follow these steps to prepare a contract project for review and publication:

1. Create a `metadata.yaml` in the repository root with the required keys: `name`, `version`.
2. Run `pip install -r requirements.txt` and `python scripts/validate_metadata.py` to validate the metadata locally.
3. Open a draft PR to request a catalog addition. In the PR description, include a link to the repository and list maintainers.
4. Provide audit information in `PUBLISH.md` if requesting publication.

Maintainers will review the metadata and run CI checks. Do not publish before audit if your contract requires it.

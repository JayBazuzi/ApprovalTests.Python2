# Python Version Check

A weekly GitHub workflow that opens an issue when the list of Python versions we support is out of date.

## Purpose
Dependabot keeps our GitHub Actions up to date, but it does not know about Python versions. New Python versions come out every year and old ones reach end of life, so without a reminder the list goes stale.

## Source of truth
`PYTHON_VERSIONS` in `setup/setup_utils.py`. `tests/test_workflow_matrix.py` already makes the workflow matrices and `ruff.toml` agree with it, so this check only looks at `PYTHON_VERSIONS`.

## What it checks
1. **New version**: a Python version newer than the newest one in `PYTHON_VERSIONS` can be installed in CI. Pre-releases (alphas, betas, release candidates) count, because we test on new versions before they are released.
   - Source: the [actions/python-versions manifest](https://raw.githubusercontent.com/actions/python-versions/main/versions-manifest.json), the same list `setup-python` installs from.
2. **End of life**: a version in `PYTHON_VERSIONS` has reached its end-of-life date.
   - Source: [endoflife.date](https://endoflife.date/api/python.json).

## Output
The script prints a short Markdown report, for example:

```
- Python 3.16 is available. Add it to PYTHON_VERSIONS.
- Python 3.11 reached end of life on 2027-10-31. Consider dropping it.
```

If everything is up to date, it prints nothing.

## Workflow
- Runs weekly, and can be started by hand.
- Runs the script. If the report is not empty, it opens an issue titled `Update supported Python versions` with the report as the body.
- If an open issue with that title already exists, it does not open another one.
- It never changes code. A person decides what to change, because dropping a version may also mean changing `python_requires` and removing old-version workarounds.

## Testing
The decision logic is a pure function that takes the supported versions, the available versions and the end-of-life dates, plus today's date, and returns the report. It is tested with approval tests and no network. Only the small part that downloads the two lists talks to the network.

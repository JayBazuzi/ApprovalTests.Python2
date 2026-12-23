# To do

- Add a tidy-code script.
- Add Windows entry points, or decide that Windows is not supported.
- Update `actions/checkout`, because CI warns that v4 targets the deprecated Node.js 20.
- Set up Dependabot, keeping `virtualenv` older than 20.22.
- GitHub's "Dependency Graph" run fails, because Dependabot does not support the Python 2.7 requirement in `setup.py`.

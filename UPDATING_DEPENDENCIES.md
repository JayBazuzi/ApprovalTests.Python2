# Updating dependencies

These are updated by hand.

## `requirements-build.txt`

`virtualenv` must stay older than 20.22, because later versions cannot create Python 2.7 environments.
To update the other pins, install `requirements-build.txt` into a new Python 3 virtual environment, upgrade them there, and copy the versions from `pip freeze`.

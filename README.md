# ApprovalTests.Python2

A minimal [approval testing](https://approvaltests.com/) library for Python 2.7, using only the standard library.

## Install

```sh
pip install git+https://github.com/JayBazuzi/ApprovalTests.Python2
```

The distribution is named `approvaltests-python2`, and you import it as `approvaltests`.
Don't install it alongside the `approvaltests` distribution from PyPI, because both use that import name.

## Use

```python
import unittest

from approvaltests import verify, verify_all


class GreetingTest(unittest.TestCase):
    def test_greeting(self):
        verify("hello")

    def test_prices(self):
        verify_all("Prices", sorted({"tea": 2, "coffee": 3}.items()))
```

A test fails when its `.received.txt` file differs from its `.approved.txt` file.
To approve the output, rename the received file to the approved file.
Sort dictionaries and sets before passing them to `verify_all`.

## Build and test

```sh
./build-and-test
```

The first run builds CPython 2.7.18 from source, which needs git, make, a C compiler, and the zlib development headers.
The package check needs Python 3.10 or later as `python3`, with its `venv` module, and access to PyPI.
To use an existing interpreter, set `PYTHON27` to its path.

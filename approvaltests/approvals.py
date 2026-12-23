import difflib
import inspect
import io
import os
import unittest


def verify(text):
    base = _current_test_path()
    approved_path = base + ".approved.txt"
    received_path = base + ".received.txt"
    received = _utf8(text)
    with open(received_path, "wb") as received_file:
        received_file.write(received)

    approved = _read(approved_path)
    if approved == _universal_newlines(received):
        os.remove(received_path)
        return

    diff = "".join(
        line if line.endswith("\n") else line + "\n"
        for line in difflib.unified_diff(
            (approved or b"").splitlines(True),
            _universal_newlines(received).splitlines(True),
            "approved",
            "received",
        )
    )
    raise AssertionError(
        "Approval mismatch\napproved: %s\nreceived: %s\n%s"
        % (_utf8(approved_path), _utf8(received_path), diff)
    )


def verify_all(header, items, formatter=None):
    lines = [_utf8(header), b""] if header else []
    for index, item in enumerate(items):
        if formatter is None:
            lines.append(b"%d) %s" % (index, _utf8(item)))
        else:
            lines.append(_utf8(formatter(item)))
    verify(b"".join(line + b"\n" for line in lines))


def _current_test_path():
    frame = inspect.currentframe()
    while frame:
        test = frame.f_locals.get("self")
        if isinstance(test, unittest.TestCase) and frame.f_code.co_name == test._testMethodName:
            source = os.path.splitext(os.path.abspath(frame.f_code.co_filename))[0]
            return "%s.%s.%s" % (source, type(test).__name__, test._testMethodName)
        frame = frame.f_back
    raise RuntimeError("verify must be called from a unittest.TestCase test method")


def _utf8(value):
    if isinstance(value, unicode):
        return value.encode("utf-8")
    return str(value)


def _read(path):
    if not os.path.exists(path):
        return None
    with io.open(path, "rb") as approved_file:
        return _universal_newlines(approved_file.read())


def _universal_newlines(data):
    return data.replace(b"\r\n", b"\n")

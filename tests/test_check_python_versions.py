from datetime import date

from approvaltests import Options, verify
from setup.check_python_versions import get_python_version_report

SUPPORTED_VERSIONS = ["3.11", "3.12", "3.13", "3.14", "3.15"]
END_OF_LIFE_DATES = {
    "3.10": date(2026, 10, 31),
    "3.11": date(2027, 10, 31),
    "3.12": date(2028, 10, 31),
    "3.13": date(2029, 10, 31),
    "3.14": date(2030, 10, 31),
    "3.15": date(2031, 10, 31),
}


def test_new_version_and_end_of_life() -> None:
    """
    - Python 3.16 is available. Add it to PYTHON_VERSIONS.
    - Python 3.11 reached end of life on 2027-10-31. Consider dropping it.
    """
    report = get_python_version_report(
        SUPPORTED_VERSIONS,
        available_versions=["3.9.18", "3.15.3", "3.16.0-beta.1", "3.16.0-alpha.7"],
        end_of_life_dates=END_OF_LIFE_DATES,
        today=date(2027, 11, 1),
    )
    verify(report, options=Options().inline())


def test_up_to_date() -> None:
    report = get_python_version_report(
        SUPPORTED_VERSIONS,
        available_versions=["3.9.18", "3.14.11", "3.15.3"],
        end_of_life_dates=END_OF_LIFE_DATES,
        today=date(2026, 12, 13),
    )
    assert report == ""

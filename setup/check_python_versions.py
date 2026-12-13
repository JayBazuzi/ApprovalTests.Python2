from datetime import UTC, date, datetime
from typing import Any

import requests

from setup.setup_utils import PYTHON_VERSIONS

AVAILABLE_VERSIONS_URL = "https://raw.githubusercontent.com/actions/python-versions/main/versions-manifest.json"
END_OF_LIFE_URL = "https://endoflife.date/api/python.json"


def get_python_version_report(
    supported_versions: list[str],
    available_versions: list[str],
    end_of_life_dates: dict[str, date],
    today: date,
) -> str:
    newest_supported = max(map(_to_minor_version, supported_versions))
    new_versions = sorted(
        {
            minor_version
            for minor_version in map(_to_minor_version, available_versions)
            if newest_supported < minor_version
        }
    )
    end_of_life_versions = [
        version
        for version in supported_versions
        if version in end_of_life_dates and end_of_life_dates[version] <= today
    ]
    lines = [
        f"- Python {_to_text(version)} is available. Add it to PYTHON_VERSIONS."
        for version in new_versions
    ] + [
        f"- Python {version} reached end of life on {end_of_life_dates[version].isoformat()}. Consider dropping it."
        for version in end_of_life_versions
    ]
    return "\n".join(lines)


def _to_minor_version(version: str) -> tuple[int, int]:
    major, minor = version.split("-", maxsplit=1)[0].split(".")[:2]
    return int(major), int(minor)


def _to_text(version: tuple[int, int]) -> str:
    return f"{version[0]}.{version[1]}"


def _download_json(url: str) -> Any:
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def get_available_versions() -> list[str]:
    return [release["version"] for release in _download_json(AVAILABLE_VERSIONS_URL)]


def get_end_of_life_dates() -> dict[str, date]:
    # "eol" is a date string, or a boolean when the date isn't known yet
    return {
        cycle["cycle"]: date.fromisoformat(cycle["eol"])
        for cycle in _download_json(END_OF_LIFE_URL)
        if isinstance(cycle["eol"], str)
    }


def main() -> None:
    print(
        get_python_version_report(
            PYTHON_VERSIONS,
            get_available_versions(),
            get_end_of_life_dates(),
            datetime.now(tz=UTC).date(),
        )
    )


if __name__ == "__main__":
    main()

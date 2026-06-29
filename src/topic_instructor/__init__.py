"""Topic Instructor application package."""

from __future__ import annotations

import os
from pathlib import Path

import appdirs

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_CREWAI_DATA_ROOT = _PROJECT_ROOT / ".crewai"


def _project_user_data_dir(
    appname: str | None = None,
    appauthor: str | bool | None = None,
    version: str | None = None,
    roaming: bool = False,
) -> str:
    del roaming

    path = _CREWAI_DATA_ROOT
    if appauthor:
        path /= str(appauthor)
    if appname:
        path /= appname
    if version:
        path /= version

    return str(path)


os.environ["LOCALAPPDATA"] = str(_CREWAI_DATA_ROOT)
appdirs.user_data_dir = _project_user_data_dir

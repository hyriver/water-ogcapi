from __future__ import annotations

import re
from pathlib import Path

import water_ogcapi

API_MD = Path(__file__).parents[1] / "docs" / "api.md"


def test_api_page_lists_every_export() -> None:
    documented = set(re.findall(r"^::: water_ogcapi\.(\w+)$", API_MD.read_text(), re.MULTILINE))
    exported = set(water_ogcapi.__all__) - {"__version__"}
    assert documented == exported

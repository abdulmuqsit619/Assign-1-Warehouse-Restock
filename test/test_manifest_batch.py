"""
- Loading the **provided** `restock_manifest.json` (see below) returns
  exactly 8 valid items and 4 errors — this is your proof that the loader
  handles a realistic, mixed-quality batch correctly

"""
from pathlib import Path

from load_func import load_manifest


DATA_PATH = Path("data") / "restock_manifest.json"


def test_provided_manifest_returns_expected_counts():
    items, errors = load_manifest(DATA_PATH)

    assert len(items) == 8
    assert len(errors) == 4
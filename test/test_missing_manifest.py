"""
- A missing manifest path raises your custom exception, verified with
  `pytest.raises`
"""
import pytest

from load_func import load_manifest
from warehouse_restock.store_error import ManifestFileNotFound


def test_missing_manifest_raises_custom_exception(tmp_path):
    missing_path = tmp_path / "does_not_exist.json"

    with pytest.raises(ManifestFileNotFound):
        load_manifest(missing_path)
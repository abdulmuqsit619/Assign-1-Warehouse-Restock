"""
**A defensive loader function**, `load_manifest(path) -> tuple[list[RestockItem], list[dict]]`
(or an equivalent shape of your choosing — document it if you deviate),
that:
- Reads a JSON file containing a list of item rows (plain dicts)
- Validates each row into a `RestockItem`
- Skips any row that fails validation and collects it into an error report
  instead of letting the whole batch crash on one bad row
- Raises your custom "not found" exception (not a bare `FileNotFoundError`)
  if the file doesn't exist
"""
import json
from pathlib import Path

from pydantic import ValidationError

from warehouse_restock.model import RestockItem
from warehouse_restock.store_error import ManifestFileNotFound


def load_manifest(path: Path) -> tuple[list[RestockItem], list[dict]]:
    valid_items: list[RestockItem] = []
    errors: list[dict] = []

    try:
        with open(path, "r") as file:
            data = json.load(file)

    except FileNotFoundError as exc:
        raise ManifestFileNotFound(
            f"Manifest file not found: {path}"
        ) from exc

    for index, row in enumerate(data):
        try:
            item = RestockItem.model_validate(row)
            valid_items.append(item)

        except ValidationError as exc:
            errors.append({
                "index": index,
                "row": row,
                "error": str(exc),
            })

    return valid_items, errors

manifest_path = Path("data") / "restock_manifest.json"

items, errors = load_manifest(manifest_path)

print(f"Valid items: {len(items)}")
print(f"Invalid items: {len(errors)}")
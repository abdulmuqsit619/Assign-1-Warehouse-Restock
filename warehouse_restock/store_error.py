"""
**A custom exception hierarchy** with at least:
- A base exception for anything this module can raise
- A specific subclass raised when the manifest file doesn't exist on disk
  (translate the standard library's `FileNotFoundError` into your own
  exception type, chained with `from` so the original error is still visible)

  
  basically for this you want a:
  Basic Error handler (handles errors that will be raised)
   - into a Filenot found error(in the case the file is not found this should raise not the basic error)
"""
import json
from pydantic import ValidationError

from warehouse_restock.model import RestockItem


#THIS IS THE BASE CASE (I.E WILL HANDLE ALL ERRORS, SHOULD ACT AS A LAST DEFENCE)
class WarehaouseRestockerError(Exception):
    pass

#WILL BE THE FILE NOT FOUND ERROR, HAS TO INHERIT FROM BASE ERROR
class ManifestFileNotFound(WarehaouseRestockerError):
    pass

class WarehouseRestocker:

    def load_manifest(self, path
    ) -> tuple[list[RestockItem], list[dict]]:

        valid_items = []
        errors = []

        try:
            with open(path, "r") as file:
                data = json.load(file)

        except FileNotFoundError as exc:
            raise ManifestFileNotFound(
                f"Manifest file is not found: {path}"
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
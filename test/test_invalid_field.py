"""
- One `@pytest.mark.parametrize` test covering three invalid-field cases
  in a single test body — an out-of-set `category`, a non-positive
  `quantity`, and a non-positive `unit_cost` — each asserting
  `pytest.raises(ValidationError)`

  can be like ---need to look up

"""
import pytest
from pydantic import ValidationError

from warehouse_restock.model import RestockItem


@pytest.mark.parametrize(
    "field, value",
    [
        ("category", "furniture"),
        ("quantity", 0),
        ("unit_cost", 0),
    ],
)
def test_invalid_fields_raise_validation_error(field, value):
    row = {
        "sku": "SKU-TEST-002",
        "warehouse": "west-1",
        "quantity": 10,
        "unit_cost": 25.50,
        "category": "electronics",
    }

    row[field] = value

    with pytest.raises(ValidationError):
        RestockItem.model_validate(row)
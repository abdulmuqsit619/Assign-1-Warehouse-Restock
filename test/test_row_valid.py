"""
this test weather- - A valid row loads correctly

can act similar to the main where we print out a row from the data sample
simmialr to the main methods from before 

"""
from load_func import load_manifest


def test_valid_row_loads_correctly(tmp_path):
    manifest = tmp_path / "manifest.json"

    manifest.write_text(
        """
        [
            {
                "sku": "SKU-TEST-001",
                "warehouse": "west-1",
                "quantity": 10,
                "unit_cost": 25.50,
                "category": "electronics"
            }
        ]
        """
    )

    items, errors = load_manifest(manifest)

    assert len(items) == 1
    assert len(errors) == 0

    assert items[0].sku == "SKU-TEST-001"
    assert items[0].warehouse == "west-1"
    assert items[0].quantity == 10
    assert items[0].unit_cost == 25.50
    assert items[0].category == "electronics"
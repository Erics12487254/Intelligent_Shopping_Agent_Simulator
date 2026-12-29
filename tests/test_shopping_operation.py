import pytest

from operations.customer_operation import CustomerOperations
from operations.shopping_operation import ShoppingOperations
from environment.shopping_list_item import ShoppingListItem


@pytest.mark.smoke
def test_start_shopping(db, monkeypatch, capsys):
    customer_id = db.generate_customer("Alex")

    db.assign_customer_personalities(
        customer_id,
        ["planner", "curious", "cautious"]
    )

    db.generate_product("Moon Burger", "food", 12.0)

    monkeypatch.setattr("builtins.input", lambda _: str(customer_id))

    monkeypatch.setattr(
        "operations.shopping_operation.generate_budget",
        lambda: 50.0
    )

    monkeypatch.setattr(
        "operations.shopping_operation.generate_shopping_list",
        lambda products: [
            ShoppingListItem(product, quantity=1)
            for product in products
        ]
    )

    customer_operations = CustomerOperations(db)
    shopping_operations = ShoppingOperations(db, customer_operations)

    shopping_operations.start_shopping()

    captured = capsys.readouterr()

    assert "Alex" in captured.out
    assert "Moon Burger" in captured.out
    assert "Remaining Budget" in captured.out
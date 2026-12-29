import pytest

from market.product import Product
from environment.shopping_list_item import ShoppingListItem
from market.conditions import BOGO


@pytest.mark.smoke
def test_shopping_list_item():
    product = Product(1, "Cola", "drink", 5.0, 5.0)

    item = ShoppingListItem(product, quantity=3)

    assert item.product_id == 1
    assert item.name == "Cola"
    assert item.quantity == 3
    assert item.unit_price == 5.0

@pytest.mark.smoke
def test_bogo_applies_free_units():
    product = Product(1, "Coca Cola", "drink", 2.0, 2.0)

    product.bogo = BOGO(
        condition_id=1,
        product_id=1,
        buy_quantity=2,
        free_quantity=1
    )

    item = ShoppingListItem(product, quantity=3)

    assert item.free_quantity == 1
    assert item.paid_quantity == 2
    assert item.total_price == 4.0


@pytest.mark.regression
@pytest.mark.parametrize(
    "quantity, expected_paid, expected_free, expected_total",
    [
        (1, 1, 0, 2.0),
        (2, 2, 0, 4.0),
        (3, 2, 1, 4.0),
        (4, 3, 1, 6.0),
        (5, 4, 1, 8.0),
        (6, 4, 2, 8.0),
    ]
)
def test_bogo_total_price(
    quantity,
    expected_paid,
    expected_free,
    expected_total
):
    product = Product(1, "Coca Cola", "drink", 2.0, 2.0)

    product.bogo = BOGO(
        condition_id=1,
        product_id=1,
        buy_quantity=2,
        free_quantity=1
    )

    item = ShoppingListItem(product, quantity=quantity)

    assert item.paid_quantity == expected_paid
    assert item.free_quantity == expected_free
    assert item.total_price == expected_total


@pytest.mark.regression
def test_product_without_bogo():
    product = Product(1, "Coca Cola", "drink", 2.0, 2.0)

    item = ShoppingListItem(product, quantity=3)

    assert item.free_quantity == 0
    assert item.paid_quantity == 3
    assert item.total_price == 6.0

@pytest.mark.regression
def test_invalid_shopping_quantity():
    product = Product(1, "Cola", "drink", 5.0, 5.0)

    with pytest.raises(ValueError):
        ShoppingListItem(product, quantity=0)

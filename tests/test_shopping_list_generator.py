import pytest

from market.product import Product
from environment.shopping_list_item import ShoppingListItem
from generators.shopping_list_generator import generate_shopping_list


@pytest.mark.smoke
def test_shopping_list_is_not_empty():
    products = [
        Product(1, "Cola", "drink", 5.0, 5.0),
        Product(2, "Burger", "food", 12.0, 12.0)
    ]

    shopping_list = generate_shopping_list(products)

    assert len(shopping_list) > 0


@pytest.mark.regression
def test_shopping_list_contains_only_available_products():
    products = [
        Product(1, "Cola", "drink", 5.0, 5.0),
        Product(2, "Burger", "food", 12.0, 12.0),
        Product(3, "Chips", "snack", 8.0, 8.0)
    ]

    shopping_list = generate_shopping_list(products)

    assert all(isinstance(item, ShoppingListItem) for item in shopping_list)
    assert all(item.product in products for item in shopping_list)


@pytest.mark.regression
def test_shopping_list_has_no_duplicate_products():
    products = [
        Product(1, "Cola", "drink", 5.0, 5.0),
        Product(2, "Burger", "food", 12.0, 12.0),
        Product(3, "Chips", "snack", 8.0, 8.0)
    ]

    shopping_list = generate_shopping_list(products)

    product_ids = [item.product_id for item in shopping_list]

    assert len(product_ids) == len(set(product_ids))


@pytest.mark.regression
def test_shopping_list_quantity_is_valid():
    products = [
        Product(1, "Cola", "drink", 5.0, 5.0),
        Product(2, "Burger", "food", 12.0, 12.0)
    ]

    shopping_list = generate_shopping_list(products)

    assert all(1 <= item.quantity <= 5 for item in shopping_list)
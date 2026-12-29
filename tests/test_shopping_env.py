import pytest

from environment.customer import Customer
from environment.shopping_env import Shopping_Environment
from environment.shopping_list_item import ShoppingListItem
from market.product import Product


@pytest.mark.smoke
def test_customer_can_buy_affordable_product():
    burger = Product(1, "Burger", "food", 12.0, 12.0)
    item = ShoppingListItem(burger, quantity=1)

    customer = Customer(1, "Alex", [item], 50.0, ["planner"])

    shop = Shopping_Environment()
    bought, skipped = shop.run_shopping_session(customer)

    assert len(bought) == 1
    assert skipped == []
    assert customer.remaining_budget == 38.0


@pytest.mark.smoke
def test_customer_skips_unaffordable_product():
    burger = Product(1, "Burger", "food", 12.0, 12.0)
    item = ShoppingListItem(burger, quantity=1)

    customer = Customer(1, "Alex", [item], 5.0, ["planner"])

    shop = Shopping_Environment()
    bought, skipped = shop.run_shopping_session(customer)

    assert bought == []
    assert len(skipped) == 1
    assert customer.remaining_budget == 5.0


@pytest.mark.regression
def test_customer_can_buy_multiple_products():
    products = [
        Product(1, "Cola", "drink", 5.0, 5.0),
        Product(2, "Chips", "snack", 8.0, 8.0),
        Product(3, "Burger", "food", 12.0, 12.0)
    ]

    shopping_list = [
        ShoppingListItem(product, quantity=1)
        for product in products
    ]

    customer = Customer(1, "Alex", shopping_list, 20.0, ["planner"])

    shop = Shopping_Environment()
    bought, skipped = shop.run_shopping_session(customer)

    assert len(bought) == 2
    assert len(skipped) == 1
    assert customer.remaining_budget == 7.0


@pytest.mark.regression
def test_customer_purchases_multiple_units():
    burger = Product(1, "Burger", "food", 12.0, 12.0)
    item = ShoppingListItem(burger, quantity=3)

    customer = Customer(1, "Alex", [item], 50.0, ["planner"])

    shop = Shopping_Environment()
    bought, skipped = shop.run_shopping_session(customer)

    assert len(bought) == 1
    assert skipped == []
    assert customer.remaining_budget == 14.0


@pytest.mark.regression
def test_customer_skips_product_when_total_quantity_is_unaffordable():
    burger = Product(1, "Burger", "food", 12.0, 12.0)
    item = ShoppingListItem(burger, quantity=3)

    customer = Customer(1, "Alex", [item], 30.0, ["planner"])

    shop = Shopping_Environment()
    bought, skipped = shop.run_shopping_session(customer)

    assert bought == []
    assert len(skipped) == 1
    assert customer.remaining_budget == 30.0
import pytest

from market.market import Market
from environment.customer import Customer


@pytest.mark.smoke
def test_market_applies_discount(db):
    product_id = db.generate_product(
        "Moon Burger", "food", 20.0
    )

    db.create_condition(
        condition_type="discount",
        scope="product",
        parameters={"percentage": 25},
        targets=[product_id]
    )

    market = Market(db)
    products = market.refresh()

    assert len(products) == 1
    assert products[0].original_price == 20.0
    assert products[0].current_price == 15.0

@pytest.mark.regression
def test_market_applies_membership_to_target_customer(db):
    db.generate_product("Moon Burger", "food", 20.0)

    customer_id = db.generate_customer("Alex")
    other_id = db.generate_customer("Sam")

    db.create_condition(
        condition_type="membership",
        scope="customer",
        parameters={"membership_name": "Gold Member"},
        targets=[customer_id]
    )

    alex = Customer(customer_id, "Alex", [], 50.0, [])
    sam = Customer(other_id, "Sam", [], 50.0, [])

    market = Market(db)

    alex_products = market.refresh(alex)
    sam_products = market.refresh(sam)

    assert "Gold Member" in alex_products[0].labels
    assert "Gold Member" not in sam_products[0].labels
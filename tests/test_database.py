
import pytest


@pytest.mark.smoke
def test_database_initializes(db):
    assert db.get_customer() == []
    assert db.get_product() == []


@pytest.mark.smoke
def test_generate_customer(db):
    customer_id = db.generate_customer("Alex")

    assert customer_id == 1
    assert db.get_customer() == [(1, "Alex")]


@pytest.mark.smoke
def test_generate_product(db):
    product_id = db.generate_product("Moon Burger", "food", 12.0)

    assert product_id == 1
    assert db.get_product() == [
        (1, "Moon Burger", "food", 12.0, 12.0)
    ]


@pytest.mark.regression
def test_customer_ids_increment(db):
    first_id = db.generate_customer("Alex")
    second_id = db.generate_customer("Blake")

    assert first_id == 1
    assert second_id == 2


@pytest.mark.regression
def test_product_ids_increment(db):
    first_id = db.generate_product("Cola", "drink", 5.0)
    second_id = db.generate_product("Burger", "food", 12.0)

    assert first_id == 1
    assert second_id == 2


@pytest.mark.regression
def test_invalid_product_category(db):
    with pytest.raises(ValueError):
        db.generate_product("Unknown", "electronics", 10.0)


# ==========================================
# CONDITION TESTS
# ==========================================

@pytest.mark.smoke
def test_create_discount_condition(db):
    product_id = db.generate_product("Moon Burger", "food", 12.0)

    condition_id = db.create_condition(
        condition_type="discount",
        scope="product",
        targets=[product_id],
        parameters={"percentage": 20}
    )

    conditions = db.get_conditions(active_only=True)

    assert len(conditions) == 1

    condition = conditions[0]

    assert condition["condition_id"] == condition_id
    assert condition["condition_type"] == "discount"
    assert condition["scope"] == "product"
    assert condition["is_active"] is True
    assert condition["targets"] == [
        ("product", product_id, None)
    ]
    assert condition["parameters"] == {"percentage": 20}


@pytest.mark.regression
def test_condition_with_multiple_product_targets(db):
    first_product = db.generate_product("Cola", "drink", 5.0)
    second_product = db.generate_product("Burger", "food", 12.0)

    condition_id = db.create_condition(
        condition_type="discount",
        scope="product",
        targets=[first_product, second_product],
        parameters={"percentage": 15}
    )

    condition = db.get_conditions()[0]

    assert condition["condition_id"] == condition_id
    assert condition["targets"] == [
        ("product", first_product, None),
        ("product", second_product, None)
    ]


@pytest.mark.regression
def test_multiple_conditions_can_target_same_product(db):
    product_id = db.generate_product("Cola", "drink", 5.0)

    discount_id = db.create_condition(
        condition_type="discount",
        scope="product",
        targets=[product_id],
        parameters={"percentage": 20}
    )

    bogo_id = db.create_condition(
        condition_type="bogo",
        scope="product",
        targets=[product_id],
        parameters={
            "buy_quantity": 1,
            "free_quantity": 1
        }
    )

    conditions = db.get_conditions(active_only=True)

    assert len(conditions) == 2

    condition_ids = {
        condition["condition_id"]
        for condition in conditions
    }

    assert condition_ids == {discount_id, bogo_id}


@pytest.mark.regression
def test_create_market_condition(db):
    condition_id = db.create_condition(
        condition_type="event",
        scope="market",
        parameters={"event_name": "Weekend Sale"}
    )

    condition = db.get_conditions()[0]

    assert condition["condition_id"] == condition_id
    assert condition["condition_type"] == "event"
    assert condition["scope"] == "market"
    assert condition["targets"] == [
        ("market", None, None)
    ]
    assert condition["parameters"] == {
        "event_name": "Weekend Sale"
    }


@pytest.mark.regression
def test_deactivate_condition(db):
    product_id = db.generate_product("Cola", "drink", 5.0)

    condition_id = db.create_condition(
        condition_type="discount",
        scope="product",
        targets=[product_id],
        parameters={"percentage": 20}
    )

    db.deactivate_condition(condition_id)

    assert db.get_conditions(active_only=True) == []

    all_conditions = db.get_conditions(active_only=False)

    assert len(all_conditions) == 1
    assert all_conditions[0]["is_active"] is False

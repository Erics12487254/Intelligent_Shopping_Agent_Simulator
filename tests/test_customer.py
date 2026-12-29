import pytest

from environment.customer import Customer


@pytest.mark.smoke
def test_customer_initialization():
    customer = Customer(
        customer_id=1,
        customer_name="Alex",
        shopping_list=[],
        budget=50.0,
        personalities=["impulsive", "curious", "planner"]
    )

    assert customer.customer_id == 1
    assert customer.customer_name == "Alex"
    assert customer.initial_budget == 50.0
    assert customer.remaining_budget == 50.0


@pytest.mark.regression
def test_customer_budget_is_independent():
    customer = Customer(
        1,
        "Alex",
        [],
        50.0,
        ["planner"]
    )

    customer.remaining_budget -= 10.0

    assert customer.initial_budget == 50.0
    assert customer.remaining_budget == 40.0
import pytest

from operations.customer_operation import CustomerOperations


@pytest.mark.smoke
def test_create_customer(db, monkeypatch):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Alex"
    )

    operations = CustomerOperations(db)
    operations.create_customer()

    customers = db.get_customer()

    assert len(customers) == 1
    assert customers[0][1] == "Alex"


@pytest.mark.regression
def test_created_customer_gets_three_personalities(db, monkeypatch):
    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Alex"
    )

    operations = CustomerOperations(db)
    operations.create_customer()

    customer_id = db.get_customer()[0][0]

    personalities = db.get_customer_personalities(customer_id)

    assert len(personalities) == 3


@pytest.mark.smoke
def test_select_customer(db, monkeypatch):
    customer_id = db.generate_customer("Alex")

    from generators.personality_generator import generate_personalities

    personalities = generate_personalities()

    db.assign_customer_personalities(
        customer_id,
        personalities
    )

    monkeypatch.setattr(
        "builtins.input",
        lambda _: str(customer_id)
    )

    operations = CustomerOperations(db)
    selected = operations.select_customer()

    assert selected["customer_id"] == customer_id
    assert selected["customer_name"] == "Alex"
    assert len(selected["personalities"]) == 3
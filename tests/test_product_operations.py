import pytest

from operations.product_operation import ProductOperations


@pytest.mark.smoke
def test_add_product(db, monkeypatch):
    inputs = iter([
        "Moon Burger",
        "1",
        "12"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    operations = ProductOperations(db)
    operations.add_product()

    products = db.get_product()

    assert len(products) == 1
    assert products[0][1] == "Moon Burger"
    assert products[0][2] == "food"
    assert products[0][3] == 12.0


@pytest.mark.regression
def test_invalid_category_does_not_add_product(db, monkeypatch):
    inputs = iter([
        "Moon Burger",
        "9"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    operations = ProductOperations(db)
    operations.add_product()

    assert db.get_product() == []


@pytest.mark.regression
def test_invalid_price_does_not_add_product(db, monkeypatch):
    inputs = iter([
        "Moon Burger",
        "1",
        "invalid"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    operations = ProductOperations(db)
    operations.add_product()

    assert db.get_product() == []
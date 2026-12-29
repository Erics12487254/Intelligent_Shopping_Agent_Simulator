import pytest

from market.product import Product


@pytest.mark.smoke
def test_product_initialization():
    product = Product(
        1,
        "Moon Burger",
        "food",
        12.0, 
        12.0
    )

    assert product.product_id == 1
    assert product.name == "Moon Burger"
    assert product.category == "food"
    assert product.original_price == 12.0
    assert product.current_price == 12.0
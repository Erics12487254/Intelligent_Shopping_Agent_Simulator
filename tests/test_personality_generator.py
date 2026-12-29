import pytest

from generators.personality_generator import (
    PERSONALITIES,
    generate_personalities
)


@pytest.mark.smoke
def test_generate_three_personalities():
    personalities = generate_personalities()

    assert len(personalities) == 3


@pytest.mark.regression
def test_personalities_are_unique():
    personalities = generate_personalities()

    assert len(personalities) == len(set(personalities))


@pytest.mark.regression
def test_generated_personalities_exist_in_catalogue():
    personalities = generate_personalities()

    assert all(
        personality in PERSONALITIES
        for personality in personalities
    )


@pytest.mark.regression
def test_customer_personalities_are_saved(db):
    customer_id = db.generate_customer("Alex")

    personalities = generate_personalities()

    db.assign_customer_personalities(
        customer_id,
        personalities
    )

    saved_personalities = db.get_customer_personalities(
        customer_id
    )

    saved_names = [
        personality[0]
        for personality in saved_personalities
    ]

    assert set(saved_names) == set(personalities)
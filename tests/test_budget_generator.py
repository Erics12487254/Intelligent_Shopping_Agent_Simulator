import pytest

from generators.budget_generator import generate_budget


@pytest.mark.smoke
def test_generated_budget_is_positive():
    budget = generate_budget()

    assert budget > 0


@pytest.mark.regression
def test_generated_budget_stays_within_distribution():
    for _ in range(100):
        budget = generate_budget()

        assert 10 <= budget <= 150


@pytest.mark.slow
def test_budget_generator_repeated_execution():
    budgets = [generate_budget() for _ in range(10000)]

    assert len(budgets) == 10000
    assert all(10 <= budget <= 150 for budget in budgets)
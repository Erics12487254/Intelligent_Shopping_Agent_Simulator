import random


BUDGET_DISTRIBUTION = [
    (10, 30, 40),
    (31, 50, 35),
    (51, 100, 20),
    (101, 150, 5)
]


def generate_budget():

    selected_range = random.choices(
        BUDGET_DISTRIBUTION,
        weights=[budget[2] for budget in BUDGET_DISTRIBUTION],
        k=1
    )[0]

    minimum, maximum, probability = selected_range

    budget = random.uniform(minimum, maximum)

    return round(budget, 2)
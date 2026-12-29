import random

from environment.shopping_list_item import ShoppingListItem


def generate_shopping_list(available_products):
    if not available_products:
        return []

    number_of_products = random.randint(1, min(5, len(available_products)))
    selected_products = random.sample(available_products, number_of_products)

    shopping_list = []

    for product in selected_products:
        quantity = random.randint(1, 5)

        item = ShoppingListItem(product, quantity)
        shopping_list.append(item)

    return shopping_list
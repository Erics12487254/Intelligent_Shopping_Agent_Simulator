class Condition:
    def __init__(self, condition_id, name, scope):
        self.condition_id = condition_id
        self.name = name
        self.scope = scope

    def __str__(self):
        return f"{self.name} ({self.scope})"


class Discount(Condition):
    def __init__(self, condition_id, product_id, percentage):
        super().__init__(
            condition_id=condition_id,
            name="Discount",
            scope="product"
        )

        if not 0 <= percentage <= 100:
            raise ValueError(
                "Discount percentage must be between 0 and 100."
            )

        self.product_id = product_id
        self.percentage = percentage

    def calculate_discount_amount(self, original_price):
        return round(
            original_price * self.percentage / 100,
            2
        )

    def __str__(self):
        return f"{self.percentage}% OFF"


class BOGO(Condition):
    def __init__(
        self,
        condition_id,
        product_id,
        buy_quantity=1,
        free_quantity=1
    ):
        super().__init__(
            condition_id=condition_id,
            name="BOGO",
            scope="product"
        )

        if buy_quantity <= 0 or free_quantity <= 0:
            raise ValueError(
                "Quantities must be greater than 0."
            )

        self.product_id = product_id
        self.buy_quantity = buy_quantity
        self.free_quantity = free_quantity

    def calculate_free_quantity(self, purchased_quantity):
        return (
            purchased_quantity // self.buy_quantity
        ) * self.free_quantity

    def __str__(self):
        return (
            f"BUY {self.buy_quantity}, "
            f"GET {self.free_quantity} FREE"
        )

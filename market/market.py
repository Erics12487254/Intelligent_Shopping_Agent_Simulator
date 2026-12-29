from market.product import Product
from market.conditions import Discount, BOGO


class Market:
    def __init__(self, database):
        self.database = database

    def refresh(self, customer=None):
        product_records = self.database.get_product()
        conditions = self.database.get_conditions(
            active_only=True
        )

        products = []

        customer_id = (
            getattr(customer, "customer_id", None)
            if customer is not None
            else None
        )

        for record in product_records:
            product = Product(*record)

            discount_amount = 0
            labels = []

            for condition in conditions:
                condition_type = condition["condition_type"]
                scope = condition["scope"]
                parameters = condition["parameters"]
                targets = condition["targets"]

                target_ids = [
                    target[1] if target[0] == "product"
                    else target[2] if target[0] == "customer"
                    else None
                    for target in targets
                ]

                # PRODUCT CONDITIONS
                if scope == "product":
                    if product.product_id not in target_ids:
                        continue

                    if condition_type == "discount":
                        discount = Discount(
                            condition["condition_id"],
                            product.product_id,
                            parameters["percentage"]
                        )

                        discount_amount += (
                            discount.calculate_discount_amount(
                                product.original_price
                            )
                        )

                        labels.append(str(discount))

                    elif condition_type == "bogo":
                        bogo = BOGO(
                            condition["condition_id"],
                            product.product_id,
                            parameters.get("buy_quantity", 1),
                            parameters.get("free_quantity", 1)
                        )

                        product.bogo = bogo
                        labels.append(str(bogo))

                # MARKET-WIDE CONDITIONS
                elif scope == "market":
                    if condition_type == "event":
                        event_name = parameters.get(
                            "event_name",
                            "Market Event"
                        )

                        labels.append(event_name)

                # CUSTOMER CONDITIONS
                elif scope == "customer":
                    if customer_id not in target_ids:
                        continue

                    if condition_type == "membership":
                        membership_name = parameters.get(
                            "membership_name",
                            "Membership Benefit"
                        )

                        labels.append(membership_name)

            # CALCULATE FINAL PRICE
            discount_amount = min(
                discount_amount,
                product.original_price
            )

            current_price = round(
                product.original_price - discount_amount,
                2
            )

            # UPDATE DATABASE
            self.database.update_current_price(
                product.product_id,
                current_price
            )

            product.current_price = current_price
            product.labels = labels

            products.append(product)

        # Update existing shopping-list objects too.
        if customer is not None:
            product_lookup = {
                product.product_id: product
                for product in products
            }

            for item in customer.shopping_list:
                updated = product_lookup.get(item.product_id)

                if updated is not None:
                    item.current_price = updated.current_price
                    item.labels = updated.labels.copy()

        return products


from market.market import Market


class ConditionOperations:

    def __init__(self, db):
        self.db = db

    def run(self):
        while True:
            print("\n=== Condition Management ===")
            print("1. Apply a Condition")
            print("2. Remove a Condition")
            print("3. View Active Conditions")
            print("4. Back")

            menu_choice = input("\nChoose an option: ").strip()

            if menu_choice == "1":
                self.apply_condition()
            elif menu_choice == "2":
                self.remove_condition()
            elif menu_choice == "3":
                self.display_active_conditions()
            elif menu_choice == "4":
                break
            else:
                print("Invalid option.")

    def display_products(self):
        products = self.db.get_product()

        if not products:
            print("\nNo products available.")
            return []

        print("\n--- Product Catalogue ---")

        for product_id, name, category, original_price, current_price in products:
            print(
                f"{product_id} - {name} ({category}) "
                f"| Current Price: ${current_price:.2f}"
            )

        return products

    def select_product(self):
        products = self.display_products()

        if not products:
            return None

        try:
            product_id = int(input("\nEnter Product ID: "))
        except ValueError:
            print("Invalid product ID.")
            return None

        for product in products:
            if product[0] == product_id:
                return product_id

        print("Product not found.")
        return None

    def apply_condition(self):
        product_id = self.select_product()

        if product_id is None:
            return

        print("\n--- Select Condition ---")
        print("1. Discount")
        print("2. BOGO")

        condition_choice = input("\nChoose a condition: ").strip()

        try:
            if condition_choice == "1":
                self.apply_discount(product_id)
            elif condition_choice == "2":
                self.apply_bogo(product_id)
            else:
                print("Invalid condition.")

        except ValueError as error:
            print(f"\nCondition could not be applied: {error}")

    def apply_discount(self, product_id):
        percentage = float(input("Discount percentage: "))

        if not 0 < percentage <= 100:
            raise ValueError("Discount must be greater than 0 and at most 100%.")

        condition_id = self.db.create_condition(
            condition_type="discount",
            scope="product",
            parameters={"percentage": percentage},
            targets=[product_id]
        )

        Market(self.db).refresh()

        print("\nDiscount applied successfully!")
        print(f"Condition ID: {condition_id}")

    def apply_bogo(self, product_id):
        buy_quantity = int(input("Buy quantity: "))
        free_quantity = int(input("Free quantity: "))

        if buy_quantity <= 0 or free_quantity <= 0:
            raise ValueError("Quantities must be greater than zero.")

        condition_id = self.db.create_condition(
            condition_type="bogo",
            scope="product",
            parameters={
                "buy_quantity": buy_quantity,
                "free_quantity": free_quantity
            },
            targets=[product_id]
        )

        print("\nBOGO applied successfully!")
        print(f"Condition ID: {condition_id}")

    def display_active_conditions(self):
        conditions = self.db.get_conditions(active_only=True)

        if not conditions:
            print("\nNo active conditions.")
            return

        products = {
            row[0]: row[1]
            for row in self.db.get_product()
        }

        customers = {
            row[0]: row[1]
            for row in self.db.get_customer()
        }

        print("\n--- Active Conditions ---")

        for condition in conditions:
            condition_id = condition["condition_id"]
            condition_type = condition["condition_type"]
            scope = condition["scope"]
            parameters = condition["parameters"]

            target_names = []

            for target_type, product_id, customer_id in condition["targets"]:
                if target_type == "product":
                    target_names.append(
                        products.get(product_id, f"Product {product_id}")
                    )
                elif target_type == "customer":
                    target_names.append(
                        customers.get(customer_id, f"Customer {customer_id}")
                    )
                else:
                    target_names.append("Entire Market")

            print(
                f"\nID: {condition_id} | "
                f"{condition_type.upper()} | "
                f"{', '.join(target_names)}"
            )

            if condition_type == "discount":
                print(f"  Offer: {parameters['percentage']:g}% off")

            elif condition_type == "bogo":
                print(
                    f"  Offer: Buy {parameters.get('buy_quantity', 1)}, "
                    f"Get {parameters.get('free_quantity', 1)} Free"
                )

            elif condition_type == "event":
                print(f"  Event: {parameters.get('event_name', 'Market Event')}")

            elif condition_type == "membership":
                print(
                    f"  Membership: "
                    f"{parameters.get('membership_name', 'Membership Benefit')}"
                )

            else:
                print(f"  Details: {parameters}")

            print(f"  Scope: {scope.title()}")

    def remove_condition(self):
        conditions = self.db.get_conditions(active_only=True)

        if not conditions:
            print("\nNo active conditions to remove.")
            return

        self.display_active_conditions()

        try:
            condition_id = int(input("\nEnter Condition ID to remove: "))
        except ValueError:
            print("Invalid condition ID.")
            return

        selected_condition = next(
            (
                condition for condition in conditions
                if condition["condition_id"] == condition_id
            ),
            None
        )

        if selected_condition is None:
            print("Active condition not found.")
            return

        self.db.deactivate_condition(condition_id)
        Market(self.db).refresh()

        print(f"\nCondition {condition_id} removed successfully!")

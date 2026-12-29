
from environment.customer import Customer
from environment.shopping_env import Shopping_Environment
from market.market import Market
from generators.budget_generator import generate_budget
from generators.shopping_list_generator import generate_shopping_list


class ShoppingOperations:
    def __init__(self, db, customer_operations):
        self.db = db
        self.customer_operations = customer_operations

    def start_shopping(self):
        selected_customer = self.customer_operations.select_customer()

        if selected_customer is None:
            return

        customer_id = selected_customer["customer_id"]
        customer_name = selected_customer["customer_name"]
        personalities = selected_customer["personalities"]

        budget = generate_budget()

        customer = Customer(
            customer_id=customer_id,
            customer_name=customer_name,
            shopping_list=[],
            budget=budget,
            personalities=personalities
        )

        market = Market(self.db)
        available_products = market.refresh(customer)

        if not available_products:
            print("\nNo products found.")
            return

        customer.shopping_list = generate_shopping_list(
            available_products
        )

        environment = Shopping_Environment()

        bought_products, skipped_products = (
            environment.run_shopping_session(customer)
        )

        self.display_shopping_results(
            customer,
            bought_products,
            skipped_products
        )

    def display_shopping_results(self, customer, bought_products, skipped_products):
        print("\n========== Shopping Session ==========")
        print(f"Customer: {customer.customer_name}")
        print(f"Personalities: {', '.join(customer.personalities)}")
        print(f"Initial Budget: ${customer.initial_budget:.2f}")

        print("\n--- Shopping List ---")

        for item in customer.shopping_list:
            original_total = item.product.original_price * item.quantity

            print(
                f"{item.name} x{item.quantity} "
                f"- ${original_total:.2f}"
        )

        print("\n--- Purchased Products ---")

        if bought_products:
            for item in bought_products:
                self.display_item_details(item)
                print("  Reason: Within budget")
        else:
            print("No products purchased.")

        print("\n--- Skipped Products ---")

        if skipped_products:
            for item in skipped_products:
                self.display_item_details(item)

                needed = round(
                    item.total_price - customer.remaining_budget,
                    2
                )

                print("  Reason: Insufficient budget")
                print(
                    f"  Available budget: "
                    f"${customer.remaining_budget:.2f}"
                )
                print(f"  Additional budget needed: ${needed:.2f}")
        else:
            print("No products skipped.")

        total_spent = sum(
            item.total_price for item in bought_products
        )

        print("\n--- Budget Summary ---")
        print(f"Initial Budget: ${customer.initial_budget:.2f}")
        print(f"Total Spent: ${total_spent:.2f}")
        print(f"Remaining Budget: ${customer.remaining_budget:.2f}")

        print("=======================================")

    def display_item_details(self, item):
        print(
            f"\n{item.name} x{item.quantity} "
            f"- ${item.total_price:.2f}"
        )

        original_price = item.product.original_price
        current_price = item.unit_price

        if current_price < original_price:
            percentage = (
                (original_price - current_price)
                / original_price
                * 100
            )

            print(
                f"  Discount: ${original_price:.2f} "
                f"→ ${current_price:.2f} "
                f"({percentage:.2f}%)"
            )

        if item.free_quantity > 0:
            bogo = item.product.bogo

            print(
                f"  BOGO: Buy {bogo.buy_quantity}, "
                f"Get {bogo.free_quantity} Free"
            )

            print(
                f"  Paid: {item.paid_quantity} | "
                f"Free: {item.free_quantity}"
            )

            savings = item.free_quantity * item.unit_price
            print(f"  BOGO savings: ${savings:.2f}")

    def run(self):
        self.start_shopping()

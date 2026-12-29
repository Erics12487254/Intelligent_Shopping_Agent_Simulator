
from generators.personality_generator import generate_personalities


class CustomerOperations:

    def __init__(self, db):
        self.db = db

    def create_customer(self):
        print("\n--- Create Customer ---")

        customer_name = input("Customer name: ").strip()

        if not customer_name:
            print("Customer name cannot be empty.")
            return

        customer_id = self.db.generate_customer(customer_name)

        personalities = generate_personalities()

        self.db.assign_customer_personalities(
            customer_id,
            personalities
        )

        print("\nCustomer created successfully!")
        print(f"Customer ID: {customer_id}")
        print(f"Customer Name: {customer_name}")
        print(f"Personalities: {', '.join(personalities)}")

    def display_customers(self):
        customers = self.db.get_customer()

        if not customers:
            print("\nNo customers found.")
            return

        print("\n--- Customer Catalogue ---")

        for customer_id, customer_name in customers:
            personality_records = self.db.get_customer_personalities(
                customer_id
            )

            personalities = [
                record[0] for record in personality_records
            ]

            print(f"\nID: {customer_id} | Name: {customer_name}")
            print(
                f"Personalities: "
                f"{', '.join(personalities) or 'None assigned'}"
            )

    def select_customer(self):
        customers = self.db.get_customer()

        if not customers:
            print("\nNo customers found.")
            return None

        self.display_customers()

        selected_id = input("\nEnter customer ID: ")

        if not selected_id.isdigit():
            print("Invalid customer ID.")
            return None

        selected_id = int(selected_id)

        selected_customer = next(
            (
                customer
                for customer in customers
                if customer[0] == selected_id
            ),
            None
        )

        if selected_customer is None:
            print("Customer not found.")
            return None

        customer_id, customer_name = selected_customer

        personality_records = self.db.get_customer_personalities(
            customer_id
        )

        personalities = [
            personality[0]
            for personality in personality_records
        ]

        return {
            "customer_id": customer_id,
            "customer_name": customer_name,
            "personalities": personalities
        }

    def run(self):
        while True:
            print("\n=== Customer Management ===")
            print("1. Create Customer")
            print("2. View Customers")
            print("3. Back")

            choice = input("\nChoose an option: ")

            if choice == "1":
                self.create_customer()

            elif choice == "2":
                self.display_customers()

            elif choice == "3":
                break

            else:
                print("Invalid option.")

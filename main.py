from database.db import Database
from operations.product_operation import ProductOperations
from operations.customer_operation import CustomerOperations
from operations.condition_operation import ConditionOperations
from operations.shopping_operation import ShoppingOperations


def main():
    db = Database()

    db.initialize_database()
    db.initialize_personalities()

    product_operations = ProductOperations(db)
    customer_operations = CustomerOperations(db)
    condition_operations = ConditionOperations(db)
    shopping_operations = ShoppingOperations(db, customer_operations)

    while True:
        print("\n=== Intelligent Shopping Agent ===")
        print("1. Product Management")
        print("2. Customer Management")
        print("3. Condition Management")
        print("4. Start Shopping")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            product_operations.run()
        elif choice == "2":
            customer_operations.run()
        elif choice == "3":
            condition_operations.run()
        elif choice == "4":
            shopping_operations.run()
        elif choice == "5":
            print("\nExiting application...")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()

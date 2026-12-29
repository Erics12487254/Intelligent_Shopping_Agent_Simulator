class ProductOperations:

    def __init__(self, db):
        self.db = db

    def add_product(self):
        print("\n--- Add Product ---")

        name = input("Product name: ").strip()

        if not name:
            print("Product name cannot be empty.")
            return

        print("\nCategories:")
        print("1. Food")
        print("2. Drink")
        print("3. Snack")

        category_choice = input("\nChoose category: ").strip()

        categories = {
            "1": "food",
            "2": "drink",
            "3": "snack"
        }

        category = categories.get(category_choice)

        if category is None:
            print("Invalid category.")
            return

        try:
            price = float(input("Product price: "))

            if price <= 0:
                print("Price must be greater than zero.")
                return

        except ValueError:
            print("Invalid price.")
            return

        product_id = self.db.generate_product(name, category, price)

        print("\nProduct added successfully!")
        print(f"Product ID: {product_id}")

    def display_products(self):
        products = self.db.get_product()

        if not products:
            print("\nNo products available.")
            return

        print("\n--- Product Catalogue ---")

        for product_id, name, category, original_price, current_price in products:
            print(
                f"{product_id} - {name} ({category}) "
                f"| Original: ${original_price:.2f} "
                f"| Current: ${current_price:.2f}"
            )

    def run(self):
        while True:
            print("\n=== Product Management ===")
            print("1. Add Product")
            print("2. View Products")
            print("3. Back")

            choice = input("\nChoose an option: ").strip()

            if choice == "1":
                self.add_product()
            elif choice == "2":
                self.display_products()
            elif choice == "3":
                break
            else:
                print("Invalid option.")

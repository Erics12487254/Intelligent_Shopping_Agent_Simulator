class ShoppingListItem:
    def __init__(self, product, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0.")

        self.product = product
        self.product_id = product.product_id
        self.name = product.name
        self.original_price = product.original_price
        self.quantity = quantity
        self.current_price = product.current_price
        self.labels = getattr(product, "labels", []).copy()

    @property
    def unit_price(self):
        return self.current_price

    @property
    def free_quantity(self):
        bogo = self.product.bogo

        if bogo is None:
            return 0

        bundle_size = bogo.buy_quantity + bogo.free_quantity
        bundles = self.quantity // bundle_size

        return bundles * bogo.free_quantity

    @property
    def paid_quantity(self):
        return self.quantity - self.free_quantity

    @property
    def total_price(self):
        return round(self.unit_price * self.paid_quantity, 2)
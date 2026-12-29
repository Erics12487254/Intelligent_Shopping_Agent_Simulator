class Product:
    def __init__(
        self,
        product_id,
        product_name,
        category,
        original_price,
        current_price
    ):
        self.product_id = product_id
        self.name = product_name
        self.category = category
        self.original_price = original_price
        self.current_price = current_price
        self.labels = []
        self.bogo = None

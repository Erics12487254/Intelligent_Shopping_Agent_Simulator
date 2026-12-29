class Shopping_Environment:
    def run_shopping_session(self, customer):
        bought_products = []
        skipped_products = []

        for item in customer.shopping_list:
            total_cost = item.total_price

            if customer.remaining_budget >= total_cost:
                customer.remaining_budget -= total_cost
                bought_products.append(item)
            else:
                skipped_products.append(item)

        return bought_products, skipped_products
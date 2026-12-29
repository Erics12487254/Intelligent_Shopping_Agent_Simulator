class Customer:
    def __init__(
        self,
        customer_id,
        customer_name,
        shopping_list,
        budget,
        personalities
    ):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.personalities = personalities
        self.shopping_list = shopping_list

        self.initial_budget = budget
        self.remaining_budget = budget

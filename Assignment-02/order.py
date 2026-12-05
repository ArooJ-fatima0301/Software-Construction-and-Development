class Order:
    """An order HAS products (composition: it owns the list)."""

    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        # Polymorphism: same call, each product works out its own cost.
        return sum(p.calculate_cost() for p in self.products)

    def show(self):
        print(f"Order for {self.customer_name}")
        for i, p in enumerate(self.products, 1):
            print(f"  {i}. {p.describe()} = {p.calculate_cost():.2f}")
        print(f"  Order total: {self.calculate_total():.2f}")

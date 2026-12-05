class Checkout:
    """Checkout HAS an order and a payment method (composition).
    It does not care which concrete payment method it gets."""

    def __init__(self, order, payment_method):
        self.order = order
        self.payment_method = payment_method

    def process(self):
        print("=" * 50)
        self.order.show()
        print("-" * 50)
        total = self.order.calculate_total()
        try:
            charged = self.payment_method.pay(total)
        except ValueError as e:
            print(f"Payment failed: {e}")
            return False
        print(f"Checkout complete. Total paid: {charged:.2f}")
        print("=" * 50 + "\n")
        return True

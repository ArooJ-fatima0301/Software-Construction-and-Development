from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    """Common role of all payment methods: pay an amount."""

    @abstractmethod
    def pay(self, amount):
        """Process the payment. Returns the total actually charged."""


class CardPayment(PaymentMethod):
    """Card: needs a valid 16 digit number and adds a 2% processing fee."""

    FEE_RATE = 0.02

    def __init__(self, card_holder, card_number):
        self.card_holder = card_holder
        self.card_number = card_number

    def _is_valid(self):
        digits = self.card_number.replace(" ", "")
        return digits.isdigit() and len(digits) == 16

    def pay(self, amount):
        if not self._is_valid():
            raise ValueError("Invalid card number")
        fee = amount * self.FEE_RATE
        charged = amount + fee
        last4 = self.card_number.replace(" ", "")[-4:]
        print(f"Card payment by {self.card_holder} (**** {last4})")
        print(f"  Amount: {amount:.2f}  Card fee (2%): {fee:.2f}")
        print(f"  Charged: {charged:.2f}")
        return charged


class CashPayment(PaymentMethod):
    """Cash on delivery: no fee, customer hands over cash and gets change."""

    def __init__(self, cash_given):
        self.cash_given = cash_given

    def pay(self, amount):
        if self.cash_given < amount:
            raise ValueError(
                f"Not enough cash: need {amount:.2f}, got {self.cash_given:.2f}")
        change = self.cash_given - amount
        print("Cash payment")
        print(f"  Amount: {amount:.2f}  Cash given: {self.cash_given:.2f}")
        print(f"  Change returned: {change:.2f}")
        return amount

from product import PhysicalProduct, DigitalProduct
from payment import CardPayment, CashPayment
from order import Order
from checkout import Checkout


def main():
    keyboard = PhysicalProduct("Mechanical Keyboard", 4500, weight_kg=1.2)
    book = PhysicalProduct("Python Book", 1800, weight_kg=0.5)
    ebook = DigitalProduct("Clean Code E-Book", 1000, file_size_mb=8)
    course = DigitalProduct("React Online Course", 3000, file_size_mb=0)

    # Order 1: paid by card
    order1 = Order("Arooj")
    order1.add_product(keyboard)
    order1.add_product(ebook)
    order1.add_product(course)
    Checkout(order1, CardPayment("Arooj", "1234 5678 9012 3456")).process()

    # Order 2: paid by cash
    order2 = Order("Ali")
    order2.add_product(book)
    order2.add_product(ebook)
    Checkout(order2, CashPayment(cash_given=3500)).process()

    # Failed payment example (not enough cash)
    order3 = Order("Sara")
    order3.add_product(keyboard)
    Checkout(order3, CashPayment(cash_given=1000)).process()


if __name__ == "__main__":
    main()

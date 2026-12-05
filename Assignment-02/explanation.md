# Design Explanation

## Inheritance
`Product` is an abstract base class holding what every product shares (name, price). `PhysicalProduct` and `DigitalProduct` extend it because both are products, but they differ in cost rules. `PaymentMethod` is another abstract base class that defines the one thing every payment method must do: `pay(amount)`. `CardPayment` and `CashPayment` extend it. Inheritance is used here because these are real "is a" relationships with a shared role, so Order and Checkout can depend on the base type only.

## Polymorphism
`Order.calculate_total()` calls `calculate_cost()` on every product without checking its type. A physical product adds a weight based shipping fee, a digital product adds a 5% tax, and each returns its own result. In the same way `Checkout.process()` calls `pay()` on whatever payment method it was given. A card adds a 2% fee and validates the card number, while cash checks the amount given and returns change. A new product type or payment method can be added without changing Order or Checkout.

## Composition
An `Order` has a list of products, and a `Checkout` has an order and a payment method. These are "has a" relationships, not "is a", so they use composition. Checkout does not know how products are priced or how money is taken, it only coordinates them. This keeps each class with one responsibility: products calculate cost, payment methods take payment, the order collects items, and checkout runs the process.

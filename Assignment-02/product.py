from abc import ABC, abstractmethod


class Product(ABC):
    """Base class: what every product shares (name, price)."""

    def __init__(self, name, price):
        if price < 0:
            raise ValueError("Price cannot be negative")
        self.name = name
        self.price = price

    @abstractmethod
    def calculate_cost(self):
        """Final cost of this product. Each product type decides how."""

    @abstractmethod
    def describe(self):
        """Short text shown on the receipt."""


class PhysicalProduct(Product):
    """Needs delivery, so a shipping fee is added based on weight."""

    SHIPPING_PER_KG = 100  # PKR per kg

    def __init__(self, name, price, weight_kg):
        super().__init__(name, price)
        self.weight_kg = weight_kg

    def shipping_fee(self):
        return self.weight_kg * self.SHIPPING_PER_KG

    def calculate_cost(self):
        return self.price + self.shipping_fee()

    def describe(self):
        return (f"{self.name} (physical, {self.weight_kg} kg) "
                f"price {self.price} + shipping {self.shipping_fee():.0f}")


class DigitalProduct(Product):
    """Instant download: no shipping, but a flat 5% digital service tax."""

    TAX_RATE = 0.05

    def __init__(self, name, price, file_size_mb):
        super().__init__(name, price)
        self.file_size_mb = file_size_mb

    def calculate_cost(self):
        return self.price * (1 + self.TAX_RATE)

    def describe(self):
        return (f"{self.name} (digital, {self.file_size_mb} MB) "
                f"price {self.price} + 5% tax")

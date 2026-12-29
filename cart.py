"""A tiny shopping cart."""


class Cart:
    def __init__(self):
        self.items = []

    def add(self, name, price, quantity=1):
        if price < 0:
            raise ValueError("price cannot be negative")
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        self.items.append({"name": name, "price": price, "quantity": quantity})

    def total(self):
        return sum(item["price"] * item["quantity"] for item in self.items)

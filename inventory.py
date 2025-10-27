# inventory.py
import json

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def to_dict(self):
        return {"name": self.name, "price": self.price, "quantity": self.quantity}


class Inventory:
    def __init__(self):
        self.__products = []        # Encapsulation (hidden attribute)
        self.__earnings = 0.0
        self.filename = "inventory_data.json"
        self.load_data()

    # Abstraction (public interfaces)
    def add_product(self, name, price, quantity):
        existing = next((p for p in self.__products if p.name.lower() == name.lower()), None)
        if existing:
            existing.quantity += quantity
            print("Updated product quantity.")
        else:
            new_product = Product(name, price, quantity)
            self.__products.append(new_product)
            print("Product added successfully.")

    def purchase_product(self, name, quantity):
        product = next((p for p in self.__products if p.name.lower() == name.lower()), None)
        if product:
            if product.quantity >= quantity:
                total_cost = product.price * quantity
                product.quantity -= quantity
                self.__earnings += total_cost
                print(f"Purchased {quantity} of {product.name}. Total: ${total_cost:.2f}")
            else:
                print("Insufficient stock available.")
        else:
            print("Product not found.")

    def show_inventory(self):
        if not self.__products:
            print("No products available.")
            return
        print("\nAvailable Stock:")
        for p in self.__products:
            print(f"{p.name} - ${p.price:.2f} x {p.quantity}")

    def show_earnings(self):
        print(f"Total earnings: ${self.__earnings:.2f}")

    # Method Overriding: redefining __str__ to print object summary
    def __str__(self):
        return f"Inventory contains {len(self.__products)} products, Total earnings: ${self.__earnings:.2f}"

    # Data persistence
    def save_data(self):
        data = {
            "products": [p.to_dict() for p in self.__products],
            "earnings": self.__earnings
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)
        print("Inventory data saved successfully.")

    def load_data(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.__products = [Product(**p) for p in data.get("products", [])]
                self.__earnings = data.get("earnings", 0.0)
        except FileNotFoundError:
            self.__products = []
            self.__earnings = 0.0

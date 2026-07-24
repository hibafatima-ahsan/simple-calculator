import json
import os

from product import Product


class FileHandler:

    def __init__(self):
        # Absolute path to the project folder
        base_folder = os.path.dirname(os.path.abspath(__file__))

        # Full path to products.json
        self.file = os.path.join(base_folder, "data", "products.json")

        # Debug: print the complete path
        print(self.file)
     # -----------------------------
    # Load Products
    # -----------------------------
    def load_products(self):

        if not os.path.exists(self.file):
            print("products.json not found!")
            return []

        with open(self.file, "r") as file:
            data = json.load(file)

        products = []

        for item in data:

            product = Product(
                item["id"],
                item["name"],
                item["price"],
                item["stock"]
            )

            products.append(product)

        return products

    # -----------------------------
    # Save Products
    # -----------------------------
    def save_products(self, products):

        data = []

        for product in products:

            data.append({
                "id": product.id,
                "name": product.name,
                "price": product.price,
                "stock": product.stock
            })

        with open(self.file, "w") as file:
            json.dump(data, file, indent=4)
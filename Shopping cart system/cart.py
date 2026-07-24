class Cart:

    def __init__(self):
        self.items = []

    def add_item(self, product, quantity):

        subtotal = product.price * quantity

        self.items.append({
            "product": product,
            "quantity": quantity,
            "subtotal": subtotal
        })

        product.reduce_stock(quantity)

        print("\nProduct added successfully.")

    def remove_item(self, product_name):

        for item in self.items:

            if item["product"].name.lower() == product_name.lower():

                item["product"].stock += item["quantity"]

                self.items.remove(item)

                print("Item removed.")

                return

        print("Item not found.")

    def view_cart(self):

        if len(self.items) == 0:
            print("\nCart is empty.")
            return

        total = 0

        print("\nYour Cart\n")

        for item in self.items:

            print(
                f"{item['product'].name} | Qty:{item['quantity']} | Subtotal:${item['subtotal']}"
            )

            total += item["subtotal"]

        print("\nTotal Bill =", total)

    def checkout(self):

        if len(self.items) == 0:

            print("Cart is empty.")

            return

        total = sum(item["subtotal"] for item in self.items)

        print("\n========== RECEIPT ==========")

        self.view_cart()

        print("\nAmount Paid:", total)

        print("Thank You For Shopping!")

        self.items.clear()
class Product:
    """
    Represents a product in the store.
    """

    def __init__(self, product_id, name, price, stock):
        self.id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    def display(self):
        print(f"{self.id:<5}{self.name:<15}${self.price:<10}{self.stock}")

    def reduce_stock(self, quantity):
        self.stock -= quantity
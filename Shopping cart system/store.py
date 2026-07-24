from file_handler import FileHandler


class Store:

    def __init__(self):
        self.file_handler = FileHandler()
        self.products = self.file_handler.load_products()

    def show_products(self):

        print("\nAvailable Products\n")

        print(f"{'ID':<5}{'Name':<15}{'Price':<10}Stock")

        for product in self.products:
            product.display()

    def find_product(self, product_id):

        for product in self.products:

            if product.id == product_id:
                return product

        return None

    def save(self):
        self.file_handler.save_products(self.products)
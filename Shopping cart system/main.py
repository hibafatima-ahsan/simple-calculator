from store import Store
from cart import Cart
from menu import show_menu


def main():

    store = Store()

    cart = Cart()

    while True:

        show_menu()

        try:

            choice = int(input("\nEnter Choice: "))

            if choice == 1:

                store.show_products()

            elif choice == 2:

                store.show_products()

                product_id = int(input("\nEnter Product ID: "))

                quantity = int(input("Enter Quantity: "))

                product = store.find_product(product_id)

                if product is None:
                    print("Invalid Product ID")

                elif quantity > product.stock:

                    print("Not enough stock.")

                else:

                    cart.add_item(product, quantity)

                    store.save()

            elif choice == 3:

                name = input("Enter Product Name: ")

                cart.remove_item(name)

                store.save()

            elif choice == 4:

                cart.view_cart()

            elif choice == 5:

                cart.checkout()

                store.save()

            elif choice == 6:

                print("Good Bye!")

                break

            else:

                print("Invalid Choice")

        except ValueError:

            print("Please enter numbers only.")

        except Exception as e:

            print("Error:", e)


if __name__ == "__main__":
    main()
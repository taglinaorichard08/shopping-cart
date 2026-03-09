class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.cart = []

    def add_item(self):
        name = input("Enter item name: ")
        price = int(input("Enter item price: "))
        quantity = int(input("Enter quantity: "))

        item = Item(name, price, quantity)
        self.cart.append(item)

        print("Item added to cart.")

    def remove_item(self):
        name = input("Enter item name to remove: ")

        for item in self.cart:
            if item.name == name:
                self.cart.remove(item)
                print("Item removed.")
                return

        print("Item not found.")

    def view_cart(self):
        if len(self.cart) == 0:
            print("Cart is empty.")
            return

        print("\nItems in Cart:")
        for item in self.cart:
            print("Name:", item.name)
            print("Price:", item.price)
            print("Quantity:", item.quantity)
            print("Total:", item.total_price())
            print("-------------------")

    def checkout(self):
        total = 0
        for item in self.cart:
            total += item.total_price()

        print("Total amount:", total)
        print("Successfully checkout.")


cart = ShoppingCart()

while True:
    print("\n1. Add Item")
    print("2. Remove Item")
    print("3. View Cart")
    print("4. Checkout")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        cart.add_item()

    elif choice == 2:
        cart.remove_item()

    elif choice == 3:
        cart.view_cart()

    elif choice == 4:
        cart.checkout()

    elif choice == 5:
        print("Program ended.")
        break

    else:
        print("Invalid choice.")

# main.py
from inventory import Inventory

def show_menu():
    print("\nInventory Management System")
    print("1. Add Product")
    print("2. Purchase Product")
    print("3. Show Inventory")
    print("4. Show Total Earnings")
    print("5. Save and Exit")

def main():
    store = Inventory()

    while True:
        show_menu()
        choice = input("Enter choice (1-5): ")

        if choice == '1':
            name = input("Enter product name: ")
            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            store.add_product(name, price, quantity)

        elif choice == '2':
            name = input("Enter product name: ")
            quantity = int(input("Enter quantity to purchase: "))
            store.purchase_product(name, quantity)

        elif choice == '3':
            store.show_inventory()

        elif choice == '4':
            store.show_earnings()

        elif choice == '5':
            store.save_data()
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()

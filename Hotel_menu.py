# Define menu
menu = {
    'pizza': 80,
    'burger': 60,
    'biryani': 120,
    'pasta': 100,
    'salad': 50,
    'coke': 30,
}

# Greet
print("Welcome to our hotel!")
print("\nMenu:")

for item, price in menu.items():
    print(f"{item.capitalize()}: ₹{price}")

order_total = 0

while True:
    item = input("\nEnter item you want to order: ").lower()

    if item in menu:
        order_total += menu[item]
        print(f"{item.capitalize()} added. Current total: ₹{order_total}")
    else:
        print("Item not available!")

    another = input("Do you want to order more? (yes/no): ").lower()
    if another != 'yes':
        break

print(f"\nYour total bill is: ₹{order_total}")
print("Thank you for visiting!")
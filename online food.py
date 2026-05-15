# Online Food Ordering System

menu = {
    1: ("Pizza", 199),
    2: ("Burger", 99),
    3: ("Sandwich", 79),
    4: ("Pasta", 149),
    5: ("French Fries", 89),
    6: ("Cool Drink", 49)
}

cart = []
total = 0

'''print("=================================")'''
print(" ONLINE FOOD ORDERING SYSTEM ")
'''print("=================================")'''

while True:
    print("\nMenu:")
    for key, value in menu.items():
        print(f"{key}. {value[0]} - ₹{value[1]}")

    choice = int(input("\nEnter item number: "))

    if choice in menu:
        qty = int(input("Enter quantity: "))

        item = menu[choice][0]
        price = menu[choice][1]

        amount = price * qty
        total += amount

        cart.append((item, qty, amount))

        print(item, "added to cart")

    else:
        print("Invalid item")

    again = input("Add more items? (yes/no): ")

    if again.lower() != "yes":
        break


print("\n========== ORDER SUMMARY ==========")

for item, qty, amount in cart:
    print(item, "x", qty, "= ₹", amount)

print("-----------------------------------")
print("Total Bill: ₹", total)
print("-----------------------------------")

name = input("Enter customer name: ")
address = input("Enter delivery address: ")

print("\nOrder placed successfully")
print("Thank you", name)
print("Your food will be delivered to:")
print(address)

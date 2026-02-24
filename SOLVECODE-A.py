print("Shopping Cart")

cart = []
price_list = {"Pen": 10, "Book": 50, "Bag": 500}

item1 = input("Enter item 1: ")
item2 = input("Enter item 2: ")

cart.append(item1)
cart.append(item2)

total = 0

for item in cart:
    total = total + price_list[item]

discount = 10
final_price = total - discount

if final_price < 0:
    print("Invalid price")
else:
    print("Final Price:", final_price)

print("Items:", cart)

for i in range(3):
    print(i)

print("Done")
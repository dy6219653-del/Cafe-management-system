menu = {
    'Pizza':120,
    'Burger':130,
    'Salad':60,
    'Coffee':70,
    'Pasta':80
}
#greet
print("welcome to DY Restaurant")
print("Pizza:Rs120\nBurger:Rs130\nSalad:Rs60\nCoffee:Rs70\nPasta:Rs80")

order_total = 0

item_1 = input("Enetr the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"your item {item_1} has been added to your order")

else:
    print("please order something else we can serve you")

another_order = input("Do you want to anthore item? (Yes/No)")
if another_order == "Yes":
    item_2 = input("Enetr the name of second item =")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f" your second item has been added with your first order")
    else:
        print(f"Ordered item {item_2} is not avaialable")
print(f"The total amount of item to pay {order_total}")
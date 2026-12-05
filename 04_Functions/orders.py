def orders(product,quantity):
    total = 0
    match product:
        case "coffee":
            price = 1.50
            total = price * quantity
        case "water":
            price = 1.00
            total = price * quantity
        case "coke":
            price = 1.00
            total = price * quantity
        case "snacks":
            price = 1.00
            total = price * quantity
        case _:
            print("Uknown command")
    return total

product_name = input()
quantity_data = float(input())
print(orders(product_name,quantity_data))
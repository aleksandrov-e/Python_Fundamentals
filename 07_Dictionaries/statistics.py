stock = {}

while True:
    command = input()

    if command == "statistics":
        break

    products = command.split(": ")
    product = products[0]
    quantity = int(products[1])

    if product not in stock:
        stock[product] = quantity
    else:
        stock[product] += quantity

print("Products in stock:")

for key, value in stock.items():
    print(f"{key} : {value}")

print(f"Total Products: {len(stock)}")
print(f"Total Quantity: {sum(stock.values())}")
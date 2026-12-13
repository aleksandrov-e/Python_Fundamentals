products = {}
command = input()
while command != "buy":
    command = command.split(" ")
    name = command[0]
    price = float(command[1])
    quantity = float(command[2])
    if name not in products:
      products[name] = {"quantity": quantity,"price": price}
    else:
        products[name]["quantity"] += quantity
        if products[name]["price"] != price:
          products[name]["price"] = price
    command = input()

for key, value in products.items():
    total_price = value["price"] * value["quantity"]
    print(f"{key} -> {total_price:.2f}")


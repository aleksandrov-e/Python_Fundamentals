TRAIN_TICKET = 150

items = input().split("|")
budget = float(input())

new_prices = []
spend_money = 0

for i in range(len(items)):
    item, price = items[i].split("->")
    price = float(price)

    if item == "Clothes" and price <= 50.00 and budget >= price:
        budget -= price
        spend_money += price
        new_price = price * 1.40
        new_prices.append(new_price)

    elif item == "Shoes" and price <= 35.00 and budget >= price:
        budget -= price
        spend_money += price
        new_price = price * 1.40
        new_prices.append(new_price)

    elif item == "Accessories" and price <= 20.50 and budget >= price:
        budget -= price
        spend_money += price
        new_price = price * 1.40
        new_prices.append(new_price)

money_made = 0

for price in new_prices:
    money_made += price

print(" ".join(f"{price:.2f}" for price in new_prices))

profit = money_made - spend_money
print(f"Profit: {profit:.2f}")

final_budget = budget + money_made

if final_budget >= TRAIN_TICKET:
    print("Hello, France!")
else:
    print("Not enough money.")
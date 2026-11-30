number_of_orders = int(input("Number of orders: "))
total_price = 0
for i in range(1,number_of_orders + 1):
    price_per_capsule = float(input("Price per capsule: "))
    if price_per_capsule < 0.01 or price_per_capsule > 100:
      i += 1
    days = int(input("Days: "))
    if days < 1 or days > 31:
      i += 1
    capsules_needed_per_day = int(input("Capsules needed per day: "))
    if capsules_needed_per_day < 1 or capsules_needed_per_day > 2000:
      i += 1
    price = price_per_capsule * days * capsules_needed_per_day
    total_price += price
    print(f"The price for the coffee is: ${price:.2f}")
else:
    print(f"Total price is {total_price:.2f}")
    
 
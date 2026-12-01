
lost_fights_counts = int(input())

helm_price = float(input())
sword_price = float(input())
shield_price = float(input())
armor_price = float(input())

expenses = 0
shield_break_counter = 0

for i in range(1, lost_fights_counts + 1):
    is_helm_broken = False
    is_sword_broken = False

    if i % 2 == 0:
        expenses += helm_price
        is_helm_broken = True

    if i % 3 == 0:
        expenses += sword_price
        is_sword_broken = True

    if is_helm_broken and is_sword_broken:
        shield_break_counter += 1
        expenses += shield_price

        if shield_break_counter % 2 == 0:
            expenses += armor_price

print(f"Gladiator expenses: {expenses:.2f} aureus")

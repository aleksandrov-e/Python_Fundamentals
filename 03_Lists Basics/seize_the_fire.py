info = input().split("#")
water = int(input())

effort = 0
total_fire = 0

print("Cells:")

for cell in range(len(info)):
    type_of_fire, range_of_fire = info[cell].split(" = ")
    range_of_fire = int(range_of_fire)

    if water < range_of_fire:
        continue

    if type_of_fire == "High" and 81 <= range_of_fire <= 125:
        water -= range_of_fire
    elif type_of_fire == "Medium" and 51 <= range_of_fire <= 80:
        water -= range_of_fire
    elif type_of_fire == "Low" and 1 <= range_of_fire <= 50:
        water -= range_of_fire
    else:
        continue

    effort += range_of_fire * 0.25
    total_fire += range_of_fire
    print(f" - {range_of_fire}")

print(f"Effort: {effort:.2f}")
print(f"Total Fire: {total_fire}")

materials = {
    "shards": 0,
    "fragments": 0,
    "motes": 0
}
junk = {}

command = input()
winner = ""

while True:
    command = command.split()

    for i in range(0, len(command), 2):
        quantity = int(command[i])
        type_material = command[i + 1].lower()

        if type_material in materials:
            materials[type_material] += quantity

            if materials[type_material] >= 250:
                winner = type_material
                materials[type_material] -= 250
                break
        else:
            if type_material not in junk:
                junk[type_material] = quantity
            else:
                junk[type_material] += quantity

    if winner != "":
        break

    command = input()

if winner == "shards":
    print("Shadowmourne obtained!")
elif winner == "fragments":
    print("Valanyr obtained!")
else:
    print("Dragonwrath obtained!")

for key, value in materials.items():
    print(f"{key}: {value}")

for key, value in junk.items():
    print(f"{key}: {value}")

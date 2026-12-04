
gifts = input().split()

command = input()

while command != "No Money":
    command = command.split()

    if command[0] == "OutOfStock":
        gift_to_remove = command[1]

        for i in range(len(gifts)):
            if gifts[i] == gift_to_remove:
                gifts[i] = "None"

    elif command[0] == "Required":
        gift = command[1]
        index = int(command[2])

        if 0 <= index < len(gifts):
            gifts[index] = gift

    elif command[0] == "JustInCase":
        gift = command[1]
        gifts[-1] = gift

    command = input()

gifts_to_print = []

for gift in gifts:
    if gift != "None":
        gifts_to_print.append(gift)

print(" ".join(gifts_to_print))

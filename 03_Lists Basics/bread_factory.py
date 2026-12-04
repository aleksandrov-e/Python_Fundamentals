events = input().split("|")

energy = 100
coins = 100

for e in range(len(events)):
    event, number = events[e].split("-")
    number = int(number)

    if event == "rest":
        gained_energy = min(number, 100 - energy)
        energy += gained_energy

        print(f"You gained {gained_energy} energy.")
        print(f"Current energy: {energy}.")

    elif event == "order":
        if energy >= 30:
            energy -= 30
            coins += number
            print(f"You earned {number} coins.")
        else:
            energy += 50
            print("You had to rest!")

    else:
        if coins >= number:
            coins -= number
            print(f"You bought {event}.")
        else:
            print(f"Closed! Cannot afford {event}.")
            break
else:
    print("Day completed!")
    print(f"Coins: {coins}")
    print(f"Energy: {energy}")
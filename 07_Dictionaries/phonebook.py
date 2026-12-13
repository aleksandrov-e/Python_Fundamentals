
contacts = {}

command = input()

while "-" in command:
    command = command.split("-")
    name = command[0]
    number = command[1]

    contacts[name] = number

    command = input()

n = int(command)

for i in range(n):
    searched_name = input()

    if searched_name in contacts:
        print(f"{searched_name} -> {contacts[searched_name]}")
    else:
        print(f"Contact {searched_name} does not exist.")

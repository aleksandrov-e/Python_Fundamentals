resources = {}
counter = 1

while True:
    command = input()

    if command == "stop":
        break

    if counter % 2 != 0:
        resource = command
    else:
        resources[resource] = int(command)

    counter += 1

for key, value in resources.items():
    print(f"{key} -> {value}")
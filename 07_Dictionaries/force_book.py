force_book = {}
command = input()

while command != "Lumpawaroo":
    if "|" in command:
        command = command.split(" | ")
        force_side = command[0]
        force_user = command[1]

        user_exists = False

        for value in force_book.values():
            if force_user in value:
                user_exists = True
                break

        if not user_exists:
            if force_side not in force_book:
                force_book[force_side] = []

            force_book[force_side].append(force_user)

    elif "->" in command:
        command = command.split(" -> ")
        force_user = command[0]
        force_side = command[1]

        for key, value in force_book.items():
            if force_user in value:
                value.remove(force_user)
                break

        if force_side not in force_book:
            force_book[force_side] = []

        force_book[force_side].append(force_user)

        print(f"{force_user} joins the {force_side} side!")

    command = input()

for key, value in force_book.items():
    if len(value) > 0:
        print(f"Side: {key}, Members: {len(value)}")
        for member in value:
            print(f"! {member}")
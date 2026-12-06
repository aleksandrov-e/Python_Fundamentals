wagons = int(input())
train = [0 for i in range(wagons)]

while True:
    command = input().split()

    if command[0] == "End":
        break

    if command[0] == "add":
        people = int(command[1])
        if len(train) < wagons:
            train.append(people)

    elif command[0] == "insert":
        index = int(command[1])
        people = int(command[2])
        if 0 <= index < len(train):
            train[index] += people

    elif command[0] == "leave":
        index = int(command[1])
        people = int(command[2])
        if 0 <= index < len(train):
            train[index] -= people

print(train)
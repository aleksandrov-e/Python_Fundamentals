
data = input().split()

while True:
    command = input()

    if command == "3:1":
        break

    command = command.split()
    action = command[0]

    if action == "merge":
        start_index = int(command[1])
        end_index = int(command[2])

        start_index = max(0, start_index)
        end_index = min(len(data) - 1, end_index)

        if start_index <= end_index:
            merged = "".join(data[start_index:end_index + 1])
            data[start_index:end_index + 1] = [merged]

    elif action == "divide":
        index = int(command[1])
        partitions = int(command[2])

        element = data.pop(index)

        if partitions > 0:
            part_length = len(element) // partitions
            parts = []

            for i in range(partitions):
                if i == partitions - 1:
                    parts.append(element[i * part_length:])
                else:
                    parts.append(element[i * part_length:(i + 1) * part_length])

            data[index:index] = parts

print(" ".join(data))

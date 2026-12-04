numbers = list(map(int, input().split(", ")))
beggars_count = int(input())

result = []

for beggar in range(beggars_count):
    total = 0

    for index in range(beggar, len(numbers), beggars_count):
        total += numbers[index]

    result.append(total)

print(result)
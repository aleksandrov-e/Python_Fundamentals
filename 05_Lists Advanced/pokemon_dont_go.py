
numbers = list(map(int, input().split()))
total = 0

while len(numbers) > 0:
    index = int(input())

    if index < 0:
        removed_number = numbers.pop(0)
        numbers.insert(0, numbers[-1])

    elif index >= len(numbers):
        removed_number = numbers.pop()
        numbers.append(numbers[0])

    else:
        removed_number = numbers.pop(index)

    total += removed_number

    for i in range(len(numbers)):
        if numbers[i] <= removed_number:
            numbers[i] += removed_number
        else:
            numbers[i] -= removed_number

print(total)

def round_numbers(numbers):
    result = list(map(lambda x: round(x), numbers))
    return result


sequence = list(map(float, input().split()))
print(round_numbers(sequence))
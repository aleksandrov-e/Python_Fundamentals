def even(numbers):
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    return even_numbers


numbers = list(map(int, input().split()))
print(even(numbers))
def absolute_value(seq):
    result = list(map(lambda x: abs(x), seq))
    return result

numbers = list(map(float, input().split()))
print(absolute_value(numbers))
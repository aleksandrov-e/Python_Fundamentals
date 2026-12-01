num = int(input())

for year in range(num + 1, 10000):
    year_string = str(year)
    is_happy = True

    for digit in year_string:
        if year_string.count(digit) > 1:
            is_happy = False
            break

    if is_happy:
        print(year)
        break
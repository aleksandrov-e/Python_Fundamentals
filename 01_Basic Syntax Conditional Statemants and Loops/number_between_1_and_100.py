number = int(input("Number: "))

while number < 1 or number > 100:
    number = int(input("Number: "))

else:
    print(f"{number} is not in range")
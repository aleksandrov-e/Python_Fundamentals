divisor = int(input("Insert divisor: "))
boundary = int(input("Insert boundary: "))
biggest = 0
for i in range(0,boundary + 1):
    num = int(i)
    if num > biggest and num % divisor == 0:
      biggest = num

print(biggest)
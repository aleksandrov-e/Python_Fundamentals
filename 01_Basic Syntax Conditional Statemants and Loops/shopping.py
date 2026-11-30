buget = int(input("Your budget is: "))
command = input()

while command != "End":
    price = int(command)
    buget -= price
    if buget <= 0:
      print("You went overdraft")
      break
    command = input()

else:
    print("You bought everything u needed.")


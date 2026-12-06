employee_happiness = map(int,input().split(" "))
happiness_factor = int(input())
emp = [x * happiness_factor for x in employee_happiness]
average = sum(emp) / len(emp)
happy_count = 0
for i in emp:
    if i >= average:
      happy_count += 1
 
if happy_count >= len(emp) / 2:
  print("Employees are happy")
else:
  print("Employees are not happy")
 
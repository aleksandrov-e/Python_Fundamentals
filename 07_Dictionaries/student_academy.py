n = int(input())
academy = {}

for i in range(n):
    student = input()
    grade = float(input())
    if student not in academy:
      academy[student] = []
      academy[student].append(grade)
    else:
        academy[student].append(grade)
        
for key, value in list(academy.items()):
    average_grade = sum(value) / len(value)
    if average_grade < 4.50:
        del academy[key]
    else:
        print(f"{key} -> {average_grade:.2f}")


 
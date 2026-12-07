number_of_electrons = int(input())
shells = []
shell_number = 1

while number_of_electrons > 0:
    capacity = 2 * shell_number ** 2
    if number_of_electrons >= capacity:
        shells.append(capacity)
        number_of_electrons -= capacity
    else:
        shells.append(number_of_electrons)
        number_of_electrons = 0
    shell_number += 1
    
print(shells)
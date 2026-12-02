n = int(input("n: "))
string = input("String: ")
strings = []
filtered = []
for _ in range(n):
    current_str = input("String: ")
    strings.append(current_str)
    if string in current_str:
      filtered.append(current_str)
      
print(strings)
print(filtered)
 
counts = {}
string = input()
for char in string:
    if char not in counts and char != " ":
       counts[char] = 0
    if char in counts:
        counts[char] += 1

for key,value in counts.items():
    print(f"{key} -> {value}")
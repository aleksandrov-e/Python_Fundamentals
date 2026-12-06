first_seq = input().split(", ")
second_seq = input().split(", ")
substrings = []
for string in first_seq:
    for string2 in second_seq:
        if string in string2:
            if string not in substrings:
              substrings.append(string)     
print(substrings)
     
 
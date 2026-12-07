message = input().split(" ")
result = []
for word in message:
    numbers = ""
    for j in word:
        
        if j.isdigit():
          numbers += j
        
        first_letter = chr(int(numbers))
    word = first_letter + word[len(numbers):]    
    word = first_letter + word[-1] + word[2:-1] + word[1]
    result.append(word)
    
print(" ".join(result))     
 
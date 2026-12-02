n = int(input("n: "))
postives = []
negatives = []
for _ in range(n):
    num = int(input("Number: "))
    if num > 0:
      postives.append(num)
    else:
        negatives.append(num)
    
print(postives)
print(negatives)
print(f"Positives count {len(postives)}")
print(f"Negatives count {len(negatives)}")
    
    
 
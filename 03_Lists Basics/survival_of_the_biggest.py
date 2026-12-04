list = list(map(int, input().split(" ")))
numbers_to_remove = int(input())
smallets = 0
for i in range(numbers_to_remove):
    if list[i] < smallets:
      list[i] = smallets
      
print(list)
 
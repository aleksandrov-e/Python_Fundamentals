number_of_rooms = int(input())
free_chairs = 0
are_needed = False
for i in range(1,number_of_rooms + 1):
    data = input().split(" ")
    chairs = data[0]
    visitors = int(data[1])
    if len(chairs) < visitors:
      print(f"{visitors - len(chairs)} more chairs needed in room {i}")
      are_needed = True
    else:
        free_chairs += len(chairs) - visitors
        
if are_needed == False:
  print(f"Game On, {free_chairs} free chairs left")
 
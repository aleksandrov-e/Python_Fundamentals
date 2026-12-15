parking = {}
n = int(input())

for i in range(n):
    command = input()
    if command.startswith("register"):
       command = command.split(" ")
       username = command[1]
       plate = command[2]
       if username not in parking:
          parking[username] = plate
          print(f"{username} registered {plate} successfully")
       else:
           print(f"ERROR: already registered with plate number {parking[username]}")
    elif command.startswith("unregister"):
        command = command.split(" ")
        username = command[1]
        if username not in parking:
          print(f"ERROR: user {username} not found")
        else:
          del parking[username]  
          print(f"{username} unregistered successfully")
        
for key,value in parking.items():
    print(f"{key} => {value}")
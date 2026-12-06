todo = ["" for i in range(0,10)]
while True:
    command = input()
    if command == "End":
      break
    [importance,note] = command.split("-")
    importance = int(importance)
    todo.pop(importance)
    todo.insert(importance,note)
  
final_todo = [task for task in todo if task != ""]
print(final_todo) 
 
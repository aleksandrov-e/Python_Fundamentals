tail = input()
body = input()
head = input()
full_body = [tail,body,head]
full_body[0],full_body[2] = full_body[2],full_body[0]
print(full_body)

message_sent = int(input())

for i in range(1, message_sent + 1):
    message = int(input())

    if message == 88:
        print("Hello")
    elif message == 86:
        print("How are you?")
    elif message < 88:
        print("GREAT!")
    else:
        print("Bye.")

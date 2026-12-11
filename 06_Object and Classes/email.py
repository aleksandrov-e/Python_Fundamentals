class Email:
    def __init__(self, sender, reciver, content, is_sent=False):
        self.sender = sender
        self.reciver = reciver
        self.content = content
        self.is_sent = is_sent

    def send(self):
        self.is_sent = True

    def get_info(self):
        return f"{self.sender} says to {self.reciver}: {self.content}. Sent: {self.is_sent}"


emails = []

while True:
    command = input()

    if command == "Stop":
        break

    command = command.split(",")
    sender = command[0]
    reciver = command[1]
    content = command[2]

    email = Email(sender, reciver, content)
    emails.append(email)

indexes = input().split(",")

for x in indexes:
    emails[int(x)].send()

for email in emails:
    print(email.get_info())
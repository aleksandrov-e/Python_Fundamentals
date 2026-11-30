
command = input()

while command != "End":
    if command != "SoftUni":
        string = command
        result = ""

        for char in string:
            result += char * 2

        print(result)

    command = input()

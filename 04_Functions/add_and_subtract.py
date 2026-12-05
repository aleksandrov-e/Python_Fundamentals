def add_and_subtract(a, b, c):

    def sum_numbers():
        result = a + b
        return result

    def subtract():
        returned = sum_numbers()
        diff = returned - c
        return diff

    print(subtract())


a = int(input())
b = int(input())
c = int(input())

add_and_subtract(a, b, c)
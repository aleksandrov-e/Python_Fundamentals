def check_if_palindrome(integers):
    for num in integers:
        if num == str(num)[::-1]:
           print("True")
        else:
            print("False")

integers = input().split(", ")

check_if_palindrome(integers)   
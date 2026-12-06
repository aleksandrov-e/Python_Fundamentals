words = input().split(" ")
palindrome = input()
palindromes = [palindrome for palindrome in words if palindrome == palindrome[::-1]]
palindrome_count = words.count(palindrome)
print(palindromes)
print(f"Found palindrome {palindrome_count} times")
def no_vowels(text):
    vowels = ["a","o","u","e","i"]
    result = [ch for ch in text if ch not in vowels]
    return "".join(result)   
text = input()
print(no_vowels(text))
     
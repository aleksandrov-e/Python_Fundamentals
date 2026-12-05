def odd_and_even_sum(number):
    odd_sum = 0
    even_sum = 0
    s = str(number)
    for i in s:
        num = int(i)
        if num % 2 == 0:
          even_sum += num
        else:
            odd_sum += num
    
    result = f"Odd sum: {odd_sum} Even sum: {even_sum}"
    return result

number = int(input())
print(odd_and_even_sum(number))

     

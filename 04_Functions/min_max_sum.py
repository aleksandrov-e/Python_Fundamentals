def min_max_sum(seq):
    min_num = min(seq)
    max_num = max(seq)
    sum_nums = sum(seq)
    print(f"The minimum number is {min_num}")
    print(f"The maximum number is {max_num}") 
    print(f"The sum number is: {sum_nums}")
    
seq = list(map(int,input().split(" ")))
min_max_sum(seq)  
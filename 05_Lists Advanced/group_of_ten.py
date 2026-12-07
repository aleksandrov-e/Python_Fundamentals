def grp(seq):
    list_grp = 10
    
    while len(seq) != 0:
        group = []
        
        for number in seq:
            if number <= list_grp:
              group.append(number)
        
        print(f"Group of {list_grp}'s: {group}")
        for number in group:
            seq.remove(number)
        list_grp += 10
         
seq = list(map(int, input().split(", ")))
grp(seq)
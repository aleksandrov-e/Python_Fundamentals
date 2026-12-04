deck = input().split(" ")
shuffles = int(input())

for _ in range(shuffles):
    middle_of_deck = len(deck) // 2
    left = deck[:middle_of_deck]
    right = deck[middle_of_deck:]
    
    new_deck = []
    for i in range(middle_of_deck):
        new_deck.append(left[i])
        new_deck.append(right[i])
        
    deck = new_deck
print(deck)
     
 



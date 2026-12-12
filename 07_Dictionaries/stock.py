products = input().split(" ")
searched_products = input().split(" ")
store = {}

for i in range(0,len(products),2):
    store[products[i]] = int(products[i+1])

for product in searched_products:
    if product in store.keys():
      print(f"We have {store[product]} of {product} left")
    else:
        print(f"Sorry we dont have {product}")
 
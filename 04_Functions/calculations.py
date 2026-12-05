def calc(operator,a,b):
    match operator:
        case "multiply":
            return a * b
        case "divide":
            return a / b
        case "add":
            return a + b
        case "subtract":
            return a - b
        
input_operator = input()
input_a = float(input())
input_b = float(input())

print(calc(input_operator,input_a,input_b))
def max(x, y):
    if x > y:
        return x
    else:
        return y

def value():

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    
    
    result = max(num1, num2)
    print(result)
value()

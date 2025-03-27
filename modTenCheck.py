def validateCreditCard(ccNum):
    ccNum=int(input("Enter a credit card number: "))
    for char in ccNum:
        if char < '0' or char > '9':
            return False
    
    total = 0
    length = len(ccNum)

    
    for i in range(length):
        number = int(ccNum[length - 1 - i])  
        
        
        if i % 2 == 1:
            number *= 2
            if number > 9:
                number -= 9  
        
        total += number  
    
    
    return total % 10 == 0

def ccNum():
    ccNum = input("Enter a credit card number: ")

    if validateCreditCard(ccNum):
        print(f"The credit card number {ccNum} is valid!")
    else:
        print("Invalid credit card entered. Please try again.")

validateCreditCard(ccNum)
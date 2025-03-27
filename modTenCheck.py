def validate_credit_card(ccNum):
    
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

def num():
    cc_num = input("Enter a credit card number: ")

    if validate_credit_card(cc_num):
        print(f"The credit card number {cc_num} is valid!")
    else:
        print(f"The credit card number {cc_num} is invalid.")

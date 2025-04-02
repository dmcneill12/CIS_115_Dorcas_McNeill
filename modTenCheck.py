def validateCreditCard(ccNum):
    
    cardlength = { 'Visa': 16}
    
    
    if len(card_number) not in cardlength.values():
        print("Invalid card.")
        return False
    
    
    def num(card_number):
        total = 0
        reverse_num = card_number[::-1]
        
        for i, digit in range(len(reverse_num)):
            n = int(digit)
            if i % 2 == 1:  
                n = n * 2
                if n > 9:  
                    n -= 9
            total += n
        
        return total % 10 == 0

   
    if num(card_number):
        print(f'The Credit Card Number {card_number} is Valid')
        return True
    else:
        print("Invalid Credit Card Entered. Please Try Again. ")
        return False


card_number = input("Enter your credit card number: ")
validateCreditCard(card_number)

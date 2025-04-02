def validateCreditCard(ccNum):
    
    cardlength = { 'Visa': 16}
    
    
    if len(card_number) not in cardlength.values():
        print("Invalid card.")
        return False
    
    
    def luhn_algorithm(card_number):
        total = 0
        reverse_digits = card_number[::-1]
        
        for i, digit in range(len(reverse_digits)):
            n = int(digit)
            if i % 2 == 1:  
                n = n * 2
                if n > 9:  
                    n -= 9
            total += n
        
        return total % 10 == 0

   
    if luhn_algorithm(card_number):
        print("Card is valid.")
        return True
    else:
        print("Invalid Credit Card Entered. Please Try Again. ")
        return False


card_number = input("Enter your credit card number: ")
validateCreditCard(card_number)

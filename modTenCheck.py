def validateCreditCard(ccNum): 
    while True:
        
        ccNum = ccNum.replace(" ", "")
        t= 0
        reverse = ccNum[::-1]  

        for i in range(len(reverse)):
            num = int(reverse[i])
            if i % 2 == 1:  
                num= num*2
                if num > 9:
                    num -= 9  
            t += num
        done=0
        if t % 10 == 0:  
            print(f"The credit card number {ccNum} is valid!")
            return done
        else:
            print(f'Credit Card {ccNum} is Invalid. Please Try Again.')
            ccNum = input("Enter a credit card number: ")
            
ccNum = input("Enter a credit card number: ")
validateCreditCard(ccNum)

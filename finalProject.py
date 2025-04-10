#ACME Corp LLC

products = {
    1: {"SKU": "usb_k981", "Price": 12.00, "Description": "USB 128 GB drive.", "Qty on hand": 1000},
    2: {"SKU": "mbpro_490", "Price": 2900.00, "Description": "Mac Book Pro 15 inch.", "Qty on hand": 45},
    3: {"SKU": "chip_1010", "Price": 48.00, "Description": "Arduino microprocessor", "Qty on hand": 325},
    4: {"SKU": "cam_78", "Price": 156.00, "Description": "Ring Camera. Model 78.", "Qty on hand": 98},
    5: {"SKU": "smt_tv_100", "Price": 359.00, "Description": "TCL Smart TV.", "Qty on hand": 225}
}
shopping_cart={}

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
            

def Product_Catalog():
    print("                Product Catalog        ")
    print("ID | Product                               | Price")
    print("1  | USB Drive(128 GB)                     | $12.00")
    print("2  | Mac Book Pro(15 inch)                 | $2900.00")
    print("3  | Arduino 1010(with bluetooth)          | $48.00")
    print("4  | Ring Camera(wireless)                 | $156.00")
    print("5  | Smart TV(TCL 70 inch)                 | $359.00")
    

Product_Catalog()


while True:
    false= 'n'
    
    ID= int(input("Choose a Product ID from the product catalog to continue: "))
    if ID in products:
        qty= int(input(f'Enter quantity for product {ID}: '))
        if ID in shopping_cart:
            shopping_cart[ID]+=qty
        else:
            shopping_cart[ID]=qty

    another_product= input('Would You Like To Add Another Product? (y or n): ')
    while another_product=='y':
        'y'==ID
        True
    while another_product=='n':
        false
    
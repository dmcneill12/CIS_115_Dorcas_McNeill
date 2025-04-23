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
            exp=input('Enter the expiration date on your card: ')
            CVV=input('Please Enter Your CVV: ')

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


addingID = True
while addingID:
    productInput = input("Choose A Product ID From The Product Catalog to Continue: ")
    ID = int(productInput)

    if ID in products:
        qtyInput = input(f"Enter quantity for product {ID}: ")
        qty = int(qtyInput)
        if ID in shopping_cart:
            shopping_cart[ID] += qty
        else:
            shopping_cart[ID] = qty
    else:
        print("Invalid product ID.")


    anotherProduct = input("Would you like to add another product (y or n)? ")
    if anotherProduct == 'n':
        checkout = input("Are you ready to check out? (y or n): ")
        if checkout == 'y':
            addingID = False
        
            

def billingInfo():
    Info={}
    print('Enter your billing/shipping information.')
    Info['FirstName']=input('Enter your first name: ')
    Info['LastName']=input('Enter your last name: ')
    Info['Address']=input('Enter your address: ')
    Info['City']=input('Enter your city: ')
    Info['State']= input('Enter state: ')
    Info['Zip']=input('Enter Zip Code: ')
    Info['Email']=input('Enter email address: ')
    Info['Phone']=input('Enter phone number: ')
    
Info=billingInfo()

def Invoice(billingInfo,shopping_cart):
    print('---------------------------------------------------------')
    print('Billing/Shipping Information')
    print('---------------------------------------------------------')
    print(Info['FirstName'], Info['LastName'])
    print("Address: ",Info['Address'])
    


ccNum=input('Please Enter Your Credit Card Number: ')
validateCreditCard(ccNum)
Invoice(billingInfo,shopping_cart)






Invoice(billingInfo,shopping_cart)

#ACME Corp LLC

products = {
    1: {"SKU": "usb_k981", "Price": 12.00, "Description": "USB 128 GB drive", "Qty on hand": 1000},
    2: {"SKU": "mbpro_490", "Price": 2900.00, "Description": "Mac Book Pro 15 inch", "Qty on hand": 45},
    3: {"SKU": "chip_1010", "Price": 48.00, "Description": "Arduino microprocessor", "Qty on hand": 325},
    4: {"SKU": "cam_78", "Price": 156.00, "Description": "Ring Camera. Model 78", "Qty on hand": 98},
    5: {"SKU": "smt_tv_100", "Price": 359.00, "Description": "TCL Smart TV", "Qty on hand": 225}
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
            print(f"The Credit Card Number {ccNum} is Valid!")
            exp=input('Enter The Expiration Date on Your Card: ')
            CVV=input('Please Enter Your CVV: ')

            return done
        else:
            print(f'Credit Card {ccNum} is Invalid. Please Try Again.')
            ccNum = input("Enter A Credit Card Number: ")
            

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
        qtyInput = input(f"Enter Quantity for Product {ID}: ")
        qty = int(qtyInput)
        if qty<= products[ID]["Qty on hand"]:
            if ID in shopping_cart:
                shopping_cart[ID]+= qty
            else:
                shopping_cart[ID] = qty
            products[ID]["Qty on hand"] -=qty
        else: 
            print('Invalid Quantity')
            
    
        
    else:
        print("Invalid Product ID.")
        
        


    anotherProduct = input("Would You Like to Add Another Product (y or n)? ")
    if anotherProduct == 'n':
        checkout = input("Are You Ready to Check Out? (y or n): ")
        if checkout == 'y':
            addingID = False
        
            


def billingInfo():
    Info={}
    print('Enter Your Billing/Shipping Information.')
    Info['FirstName']=input('Enter Your First Name: ')
    Info['LastName']=input('Enter Your Last Name: ')
    Info['Address']=input('Enter Your Address: ')
    Info['City']=input('Enter Your City: ')
    Info['State']= input('Enter State: ')
    Info['Zip']=input('Enter Zip Code: ')
    Info['Email']=input('Enter Email Address: ')
    Info['Phone']=input('Enter Phone Number: ')
    return Info
    
Info=billingInfo()

def Invoice(Info, shopping_cart,products):
    print('---------------------------------------------------------')
    print('              Billing/Shipping Information               ')
    print('---------------------------------------------------------')
    print('Name:',Info['FirstName'], Info['LastName'])
    print("Address:",Info['Address'])
    print('City:',Info['City'])
    print('State:',Info['State'])
    print('Zip/Postal Code:',Info['Zip'])
    print('Email:', Info['Email'])
    print('Phone Number:',Info['Phone'])
    print('---------------------------------------------------------')
    print('                Shopping Cart Information                ')
    print('---------------------------------------------------------')
    print('*********************************************************************')
    print('SKU           Qty        Price       Description          Total')
    print('*********************************************************************')
    Total=0
    for ID in shopping_cart:
        item=products[ID]
    
        Quantity= shopping_cart[ID]
        Price= item["Price"]
        
        LT= Quantity*Price
         
        print(item['SKU'], '\t', Quantity, '\t', '$',Price, '\t',item["Description"],'\t',"$", LT)

        
        Total=Total+LT
    
        
    print('*********************************************************************')
    print('Cart Total:',"$",Total)



    
    
    
ccNum=input('Please Enter Your Credit Card Number: ')
validateCreditCard(ccNum)
Invoice(Info,shopping_cart,products)

# this program allows the user to enter a number and check its range
x = int(input("Enter a number between 0 and 100:"))
while x :
    x = int(input("Enter a number between 0 and 100:"))
    num = int(x)
    if 0 <= num <= 100:
        print(x)
    else: print("Sorry, the number you entered is out of range!")

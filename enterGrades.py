# this program lets the user enter 10 grades and print to the console
G = int(input("Enter Your grades:"))
keep_going = 'Y'
while keep_going == 'Y':
    G = int(input("Enter Your Grades:"))
    X = int(G)
    print("Your Grades Are:",X)
    keep_going = input("Do You Want To Add Another Grade (Enter Y For Yes):")
if (keep_going > "Y"):
    print("The user has entered'X' grades and is now done")
else: print(keep_going)
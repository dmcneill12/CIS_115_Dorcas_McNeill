# this program lets the user enter 10 grades and print to the console
G = int(input("Enter The Number of grades:"))
output = int(G)

keep_going = 'Y'
while keep_going == 'Y':
    g = int(input("Enter Your Grades:"))
    X = int(output)
    print("Your grade is:",int(g))
    keep_going = input("Do You Want To Add Another Grade (Enter Y For Yes):")
if (X != "Y"):
    print(f"The user has entered {X} Grades and Is Now Done")
else :print(keep_going)

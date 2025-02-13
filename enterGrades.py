# this program lets the user enter 10 grades and print to the console
G = int(input("Enter The Number of grades:"))
output = 0
done = False

while output < G:
    g = int(input("Enter Your Grades:"))
    output= output+1
    print(f'You Entered:{g}')

if output >= G:
    print(f'The User entered {G} grades and is now done')
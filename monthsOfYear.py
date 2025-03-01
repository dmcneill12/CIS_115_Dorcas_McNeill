def months_of_year(startMonth,endMonth):
    m =["January","February","March","April","May","June","July","August","September","October","November","December"]
    return m[startMonth:endMonth]


def month():
    startMonth = int(input("Enter the first month number : "))
    endMonth = int(input("Enter the second month number ): "))
    months = months_of_year(startMonth, endMonth)
    print("The months are:")
    for month in months:
        print(month)

month()
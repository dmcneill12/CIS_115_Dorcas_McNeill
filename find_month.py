def search(month):
    months=["January","February","March","April","May","June","July","August","September","October","November","December"]
    search= input("Enter A Month: ")
    if search in months:
        print(f'We found{month} in months list. Search successful!')
    else:
        print(f'We could not find{month} in the months list.')


names_and_addresses = {
    "firstPerson": {
        "firstName": "Angel",
        "lastName": "Smith",
        "city": "Greensboro",
        "state": "NC",
        "zipCode": "10001",
        "phoneNumber": "910-555-2018"
    },
    "secondPerson": {
        "firstName": "Alexander",
        "lastName": "Hinson",
        "city": "Orlando",
        "state": "FL",
        "zipCode": "29834",
        "phoneNumber": "913-545-5678"
    },
    "thirdPerson": {
        "firstName": "Mark",
        "lastName": "Leno",
        "city": "Greenville",
        "state": "SC",
        "zipCode": "29854",
        "phoneNumber": "803-655-2165"
    }
}

def print_dictionary(names_and_addresses):
    for key, value in names_and_addresses.items():
        print(f'{key}:')
        for value in value.values():  
            print(f'  {value}')
print_dictionary(names_and_addresses)

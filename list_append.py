def append_to_list(value):
  my_list.append(value)

my_list = []

value1 = input("Enter a value: ")
append_to_list(value1)

done = False
while True:
  value2 = input("Would you like to add another value?(y or n): ")

  if value2 == 'y':
    newValue = input("Enter a value: ")
    append_to_list(newValue)
  if value2>= 'n':
    print(my_list)
    done

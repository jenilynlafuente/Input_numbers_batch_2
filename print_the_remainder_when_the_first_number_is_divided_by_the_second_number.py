first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

if second_number != 0:
    remainder = first_number % second_number
    print("The remainder is:", remainder)
else:
    print("Cannot divide by zero")
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

if first_number < second_number:
    for number in range(first_number + 1, second_number):
        print(number)
elif second_number < first_number:
    for number in range(second_number + 1, first_number):
        print(number)
else:
    print("Both numbers are equal, no numbers in between")
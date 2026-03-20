numbers = []

for i in range(10):
    user_number = float(input(f"Enter number {i+1}: "))
    numbers.append(user_number)

result = numbers[0]
for num in numbers[1:]:
    result -= num

print("The result after subtraction is:", result)
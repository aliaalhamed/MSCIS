print("Day04 - Multiplication Table")

print("Let's print the multiplication table for a given number.")
number = int(input("Enter a number to print its multiplication table: "))
for i in range(1, 13):
    result = number * i
    print(f"{number} x {i} = {result}")
print("Day04: Sumation of n numbers")
print("Let's calculate the sum of n numbers.")
n = int(input("Enter a positive integer n: "))

sum_of_numbers = 0
for i in range(1, n + 1):
    x = int(input(f"Enter number {i}: "))
    sum_of_numbers += x
else:
    print("Now we'll give you the result.")
print(f"The sum of the {n} numbers is: {sum_of_numbers}")
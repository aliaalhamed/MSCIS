print ("Day2: Calculation")


print("Let's do some calculations.")
print("Please enter two numbers.")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print(f"The sum of {num1} and {num2} is: {num1 + num2}")
print(f"The difference of {num1} and {num2} is: {num1 - num2}")
print(f"The product of {num1} and {num2} is: {num1 * num2}")
if num2 != 0:
    print(f"The quotient of {num1} and {num2} is: {num1 / num2}")       
else:
    print("Cannot divide by zero.")
    
print(f"The remainder of {num1} divided by {num2} is: {num1 % num2}")
print(f"The result of {num1} raised to the power of {num2} is: {num1 ** num2}")
print("-- End of calculations --")


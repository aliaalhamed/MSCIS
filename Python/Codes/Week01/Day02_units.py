print("Day02 - Units Transformation")

print("Let's convert some units.")
# Convert inches to centimeters 
inches = float(input("Enter the length in inches: "))
centimeters = inches * 2.54     

print(f"{inches} inches is equal to {centimeters} centimeters.")
print("Let's convert some more units.")
print("Please enter the length in feet.")
# Convert feet to meters
feet = float(input("Enter the length in feet: "))
meters = feet * 0.3048
print(f"{feet} feet is equal to {meters} meters.")
print("Let's convert some more units.")

# Convert pounds to kilograms
pounds = float(input("Enter the weight in pounds: "))
kilograms = pounds * 0.453592
print(f"{pounds} pounds is equal to {kilograms} kilograms.")
# Convert gallons to liters
gallons = float(input("Enter the volume in gallons: ")) 
liters = gallons * 3.78541
print(f"{gallons} gallons is equal to {liters} liters.")    


# Convert Fahrenheit to Celsius
fahrenheit = float(input("Enter the temperature in Fahrenheit: "))  
Celsius = (fahrenheit - 32) * 5/9
print(f"{fahrenheit} degrees Fahrenheit is equal to {Celsius} degrees Celsius.")        
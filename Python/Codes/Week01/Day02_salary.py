print("Dy02 - Salary Calculation")

print("Let's calculate your salary.")
# Get user input for hourly wage and hours worked
hourly_wage = float(input("Enter your hourly wage: "))
hours_worked = float(input("Enter the number of hours worked in a week: ")) 
# Calculate weekly salary
weekly_salary = hourly_wage * hours_worked  
taxes = weekly_salary * 0.15  # Assuming a flat tax rate of 15%
net_salary = weekly_salary - taxes  # Calculate net salary after taxes
print(f"Your weekly salary before taxes is: ${weekly_salary:.2f}")
print(f"Taxes deducted: ${taxes:.2f}")
print(f"Your net weekly salary after taxes is: ${net_salary:.2f}")
print("Day 1: Checking Passing | Failure")

print("Let's check if you are passing or failing.")
score = float(input("Enter your score (0-100): "))
if score >= 50:
    print("Congratulations! You are passing.")
else:
    print("Sorry, you are not passing. Better luck next time.")
    
# Another way to check success using a ternary operator
result = "Passed" if score >= 50 else "Failed"
print(f"Based on your score, you are {result}.")

print("Your rating according to your score is:  ")
if score >= 90:
    print("Excellent")  
elif score >= 80:
    print("V.Good")   
elif score >= 70:
    print("Good")
elif score >= 50:
    print("Average")
else:
    print("Poor")   

print("Thank you for checking your passing status!")
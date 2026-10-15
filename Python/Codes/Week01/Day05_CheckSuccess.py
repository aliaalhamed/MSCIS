print("Day05: Check the students Success accordinng to thier Grades")

score = float(input("Enter your score (0-100): "))

def Check_pass(score):
    print("Congratulations! You are passing.") if score > 50 else print("Sorry, you are not passing. Better luck next time.")
    

def Rating(score):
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
    
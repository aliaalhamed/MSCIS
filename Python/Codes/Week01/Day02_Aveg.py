print("Day 02 - Course grades Average")

print("Enter the grades for 5 courses.")
grade1 = float(input("Enter the grade for course 1: "))
grade2 = float(input("Enter the grade for course 2: ")) 
grade3 = float(input("Enter the grade for course 3: "))
grade4 = float(input("Enter the grade for course 4: "))
grade5 = float(input("Enter the grade for course 5: "))

average_grade = int((grade1 + grade2 + grade3 + grade4 + grade5) / 5)
print(f"The average grade for the 5 courses is: {average_grade}")
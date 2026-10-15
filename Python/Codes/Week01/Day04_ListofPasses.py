print("Day04: Passes through a list")

print("Let's count how many passes in a list")
passes = ["Pass", "Pass", "Fail", "Pass", "Fail", "Pass", "Pass", "Fail", "Pass", "Pass"]
count = 0
for pass_num in passes:
    if pass_num == "Pass":
        count += 1
print(f"There are {count} passes in the list.")
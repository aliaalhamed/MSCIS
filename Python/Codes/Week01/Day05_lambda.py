print("Day05: Use Lambda inside a function,")
print("Let's double and triple your number")


num = int(input("Enter Your number: "))


def the_function(n):
    return lambda num : num * n

num_Triple = the_function(3)
num_Double = the_function(2)


print(f"The double of your number {num} is:{num_Double(num)} ")
print(f"The Triple of your number {num} is:{num_Triple(num)} ") 
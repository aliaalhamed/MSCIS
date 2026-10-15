print ("Hello World!")
print ("Hello", "How are you?!")  #this is a single comment
"""
This is ablock comment

"""
"""
x=input("Enter your name: ")
y=input("Enter your age: ")
z=input("Enter your city: ")
print("Hello, ", x, "you are ", y, " years old and you live in ", z)
"""
"""
if 5>3:
    print("5 is greater than 3")
    
    """
    
x = "Awesome"

def myfunc():
    x="fantastic"
    print("Python is " + x)
    
myfunc()
print("Python is " + x)


print("-------------Another Example of a function -----------")

def myfunc():
   global x
   x="fantastic"
   print("Python is " + x)
    
myfunc()
print("Python is " + x)
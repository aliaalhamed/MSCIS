print("Day06- Tuples")


print("There is two ways to announce Tuples")


Tupl = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango") # This way like lists
Tupl_Construc = tuple(("Uno","dos","tres","quatro","cinco","sies","siete","Ocho","nueve","dies")) # this way is acting as class using constructor

print(Tupl[:4])

if "dos" in Tupl_Construc:
  print("Yes, 'dos' is in the numeros tuple")
  
  
# Packing & Unpacking 

fruits = ("apple","banana")
(red,yellow) = fruits

print(red)
print(yellow)

(one,two,three,*four) = Tupl_Construc
print(one)
print(two)
print(three)
print(four) # Resulit is ['quatro', 'cinco', 'sies', 'siete', 'Ocho', 'nueve', 'dies'] as list 


print("This one if the astrik is in the middle")

(one,two,three,*four, five,six) = Tupl_Construc

print(one)
print(two)
print(three) # 
print(four) # Will match "quatro","cinco","sies","siete","Ocho" as  list 
print(five) # Will match nueve 
print(six) # will match dies


# Multiply Tuples 

fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2 

print(mytuple) # Result: ('apple', 'banana', 'cherry', 'apple', 'banana', 'cherry')

# Join Two Tuples 
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)

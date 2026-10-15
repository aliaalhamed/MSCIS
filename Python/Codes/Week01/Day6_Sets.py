print("Day06 - Sets")

print("Sets are unordered and doesnt have indexes")

myset = {1,2,3,4,5,6}
print(myset)


for x in myset:
  print(x)
  
print(2 in myset) # Result is: True 

# Updating Sets : 

set1 = {"a", "b" , "c", 3}
set2 = {1, 2, 3}

set1.update(set2)
print("This is using update")
print(set1) 

set3 = set1.union(set2) # union is by using third sets 
print("This is using union")
print(set3) # Result : {1, 2, 3, 'b', 'a', 'c'} is changing everytime
# Any duplication will be deleted 


# Keep ONLY the Duplicates 
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}

x.intersection_update(y)  # Result: {'apple'} will return the duplicated item 
print(x)
z = x.intersection(y) # Result: {'apple'} This will create a new set with the duplicated item
print(z) 
x.symmetric_difference_update(y) # Keep the items that are not present in both sets: {'google', 'microsoft'}
print(x)
z = x.symmetric_difference(y) # Return a set that contains all items from both sets, except items that are present in both: 
print(z)




print("Day 6: Working with Lists")


cars=["Toyota","Honda","Ford","Chevrolet"]
print("List of cars:", cars)
print("Accessing elements in the list:")
print("First car:", cars[0])

print("Length of the array:", len(cars))

print(cars[-1])


thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5]) # Result is: ['cherry', 'orange', 'kiwi']
print(thislist[:4]) # Result is: ['apple', 'banana', 'cherry', 'orange']
print(thislist[2:]) # Result is: ['cherry', 'orange', 'kiwi', 'melon', 'mango']
print(thislist[-4:-1]) # Result is: ['orange', 'kiwi', 'melon']

if "apple" in thislist:
    print("Yes, 'apple' is in the fruits list") # To Check if an item exists in the list
    
thislist[1] = "blackcurrant" # Change item value
print(thislist)

thislist[1:3] = ["blackcurrant", "watermelon"] # Change a range of item values
print(thislist) # Result is: ['apple', 'blackcurrant', 'watermelon', 'orange', 'kiwi', 'melon', 'mango']


thislist[1:3] = ["watermelon"]
print(thislist) # Result is: ['apple', 'watermelon', 'kiwi', 'melon', 'mango'] 

thislist.insert(2, "Lemon")
print(thislist) # Result is: ['apple', 'watermelon', 'Lemon', 'kiwi', 'melon', 'mango']


thislist.append("orange") # Add an item to the end of the list
print(thislist) # Result is: ['apple', 'watermelon', 'Lemon', 'kiwi', 'melon', 'mango', 'orange']

thislist.extend(["grapes", "papaya"]) # Add elements from another list to the current list
print(thislist) # Result is: ['apple', 'watermelon', 'Lemon', 'kiwi', 'melon', 'mango', 'orange', 'grapes', 'papaya']

thislist.remove("Lemon") # Remove an item from the list
print(thislist) # Result is: ['apple', 'watermelon', 'kiwi', 'melon', 'mango', 'orange', 'grapes', 'papaya']

thislist.pop(3) # Remove the item at the specified index
print(thislist) # Result is: ['apple', 'watermelon', 'kiwi', 'mango', 'orange', 'grapes', 'papaya'] the removed item is 'melon'

thislist.pop() # Remove the last item in the list 
print(thislist) # Result is: ['apple', 'watermelon', 'kiwi', 'mango', 'orange', 'grapes'] the removed item is 'papaya' 

thislist.clear()
print(thislist) # Result is: [] the list is now empty

del thislist # Delete the list completely
# print(thislist) # This will raise an error because the list no longer exists




# New List to the same name list
thislist = ["apple", "banana", "cherry"]


print("The items without index is:") # This will print each item in the list
for x in thislist:
  print(x) # This will print each item in the list

print("The items with index is:") # This will print each item in the list using its index
for i in range(len(thislist)):
  print("The item at index", i, "is:", thislist[i]) # This will print each item in the list using its index
  
  
# List Using While 
print("The items with index using while loop is:") # This will print each item in the list using its index
i = 0   
while i < len(thislist):
  print("The item at index", i, "is:", thislist[i]) # This will print each item in the list using its index
  i += 1

# This is a list comprehension that will print each item in the list using a single line of code shorthand
print("The items with index using loop shorthand is:") # This will print each item in the list using its index  
[print(x) for x in thislist] 


print("This is using List Comprehension:")


Fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newFruits = [x for x in Fruits if "a" in x] # This will create a new list with only the items that contain the letter "a"
print(newFruits) # Result is: ['apple', 'banana', 'mango']

newSorted = sorted(Fruits) # This will create a new list with the items sorted in alphabetical order
print(newSorted) # Result is: ['apple', 'banana', 'cherry', 'kiwi', 'mango']

# Another way to sort the list is to use the sort() method, which will sort the list in place and return None
Fruits.sort() # This will sort the list in place and return None

sortedReverse = sorted(Fruits, reverse=True) # This will create a new list with the items sorted in reverse alphabetical order
# Result is: ['mango', 'kiwi', 'cherry', 'banana', 'apple']
print(sortedReverse) # Result is: ['mango', 'kiwi', 'cherry', 'banana', 'apple']    

# Another way to sort the list in reverse order is to use the sort() method with the reverse parameter set to True, which will sort the list in place and return None
Fruits.sort(reverse=True) # This will sort the list in place and return None    

newlis = [x if x != "banana" else "orange" for x in Fruits] # This will create a new list with all the items except "banana" and replace it with "orange"
print(newlis) # Result is: ['apple', 'orange', 'cherry', 'kiwi', 'mango'] 




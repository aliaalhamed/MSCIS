# Customize Sort Function 
print("Day06 - Customize Sort Function for a List ")

# Sort the list based on how close the number is to 50:

def myfunc(n):
    return abs(n - 50)

Numbers = [100, 50, 65, 82, 23]
Numbers.sort(key=myfunc)
print(Numbers) # Result is: [50, 65, 82, 23, 100] the list is now sorted based on how close the number is to 50

# Sorting is case-sensitive, which means that all capital letters will be sorted before lower case letters:
print("Sort the list in case-sensitive order:") # Will lower-case the letters before sorting the list
def myfunc(n):  
  return n.lower()

list1 = ["banana", "Orange", "Kiwi", "cherry"]
list1.sort(key=myfunc)
print(list1) # Result is: ['banana', 'cherry', 'Kiwi', 'Orange']

# Another way to sort the list is to use the sorted() function, which will return a new list and leave the original list unchanged:
print("Sort the list in case-sensitive order using sorted() function:") # Will lower-case the letters before sorting the list
list2 = ["banana", "Orange", "Kiwi", "cherry"]  
list2.sort(key = str.lower) # This will sort the list in case-sensitive order using the sorted() function
print(list2) # Result is: ['banana', 'cherry', 'Kiwi', 'Orange']    


# Sorting in reverse
list2.reverse()
print(list2) # Result is: ['Orange', 'Kiwi', 'cherry', 'banana'] the list is now sorted in reverse order


# Copying the list 
# list1 = list2 is wrong because it will not create a new list, but will create a reference to the original list.
list1 = list2.copy() # This will create a new list that is a copy of the original list, and will not affect the original list if the new list is changed.
# Another Method is to use the list() function, which will create a new list that is a copy of the original list, and will not affect the original list if the new list is changed.
list3 = list(list2) # This will create a new list that is a copy of

# So now list1 and list3 are copies of list2, and will not affect the original list if the new lists are changed.

# Joining two lists
list4 = list1 + list3 # This will create a new list that is a combination
print(list4) # Result is: ['Orange', 'Kiwi', 'cherry', 'banana', 'Orange', 'Kiwi', 'cherry', 'banana'] the list is now a combination of list1 and list3

# Three ways to join two lists 
A = ["a", "b", "c"]
B = [1, 2, 3] 
# First using + symbole 
B = A + B # This will create a new list that is a combination of A and B
print(B) # Result is: ['a', 'b', 'c', 1, 2, 3] the list is now a combination of A and B

# Second using append() method  
for x in B: # This will add each item in B to the end of A
  A.append(x) # This will add each item in B to the end of A
print(A) # Result is: ['a', 'b', 'c', 1, 2, 3] the list is now a combination of A and B in list A, and will not affect the original list B if the new list is changed.
# Third using extend() method
A.extend(B) # This will add each item in B to the end of A  
# Result is: ['a', 'b', 'c', 1, 2, 3] the list is now a combination of A and B in list A, and will not affect the original list B if the new list is changed.

print("Day04: Looping in a range")

for i in range(6):
    print(f"Iteration {i}: This is a loop example.")
# The result of the above code will be from 0 to 5, as the range function generates numbers starting from 0 (inclusive) up to the second argument (exclusive).

for i in range(1, 6):
    print(f"Iteration {i}: This is a loop example.")
# The result of the above code will be from 1 to 5, as the range function generates numbers starting from the first argument (inclusive) up to the second argument (exclusive). So the output will be 1, 2, 3, 4, 5.

for i in range(2,5):
    print(f"Iteration {i}: This is a loop example.")    
# The result of the above code will be from 2 to 4, as the range function generates numbers starting from the first argument (inclusive) up to the second argument (exclusive). So the output will be 2, 3, 4.

for i in range(1, 10, 2):
    print(f"Iteration {i}: This is a loop example.")
    # The result of the above code will be from 1 to 9, with a step of 2, as the range function generates numbers starting from the first argument (inclusive) up to the second argument (exclusive), incrementing by the third argument (step). So the output will be 1, 3, 5, 7, 9.


for i in range(10, 1, -2):
    print(f"Iteration {i}: This is a loop example.")
else:
    print("Loop has completed.")
    # The result of the above code will be from 10 to 2, with a step of -2, as the range function generates numbers starting from the first argument (inclusive) up to the second argument (exclusive), incrementing by the third argument (step). So the output will be 10, 8, 6, 4, 2.
    
    
for x in range(6):
  if x == 3: break
  print(x)
else:
  print("Finally finished!")
# The result of the above code will be 0, 1, 2, as the loop will break when x equals 3. The else block will not be executed because the loop was terminated by a break statement.


# Nested For 

adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
  for y in fruits:
    print(x, y)
    
# Result will be red apple, red banana, red cherry, big apple, big banana, big cherry, tasty apple, tasty banana, tasty cherry. The outer loop iterates over the list of adjectives and the inner loop iterates over the list of fruits. For each adjective, it pairs with each fruit and prints the combination.
print("Day10 - Error Handling")

# print(x)


"""try:
  print(x)
except:
  print("An exception occurred") """
  
try:
  print(x)
except NameError:
  print("Variable x is not defined") # We use this way if we want to specific a specil error handling to a specific mistake
except:
  print("Something else went wrong") # Other errors will take this message 
  
  
  
try:
  print("Hello")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong") # We use else : if we want something to happen if there is no error in excusion 
  
  
  
try:
  print(x)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished") # this will excute the except of try and ignoring the eerror and complete the excution 
  # Result : Something went wrong
#  The 'try except' is finished


# This can be useful to close objects and clean up resources: 
try:
  f = open("demofile.txt")
  f.write("Lorum Ipsum")
except:
  print("Something went wrong when writing to the file")
finally:
  f.close() # REsult: Something went wrong when writing to the file
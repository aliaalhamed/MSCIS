print("Week02 - Day01- File Handling")

f = open("demofile.txt")
#print(f.read()) # To return the full text 
#print(f.read(5)) # To return the first 5 characters # Result: Hello 
print(f.readline()) # To return the first line Rsults: Hello! Welcome to demofile.txt

f.close()
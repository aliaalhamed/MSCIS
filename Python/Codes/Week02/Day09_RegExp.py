import re

txt = "The rain in Spain"
x = re.findall("ai", txt) # 
print(x)# ['ai', 'ai']

x = re.findall("Portugal", txt) #  
print(x) # [] 



txt = "The rain in Spain"
x = re.search("ain", txt) # 

print(x) #<re.Match object; span=(5, 8), match='ain'>
print("The first white-space character is located in position:", x.start()) #The first white-space character is located in position: 5




txt = "The rain in Spain"
x = re.split("\s", txt) # ['The', 'rain', 'in', 'Spain']
print(x)

x = re.split("\s", txt, 1) #['The', 'rain in Spain'] 
print(x)


x = re.sub("\s", "9", txt) #The9rain9in9Spain
x = re.sub("\s", "9", txt, 2) # The9rain9in Spain 
print(x)
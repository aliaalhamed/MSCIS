print("Day06 - Dictionary")

thisDict = {
    "brand" : "Ford",
    "model" : "Mustang",
    "year"  : 1964
}

print(thisDict)


car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

# To get all keys 
x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x) #after the change

# To get all Values 
x = car.values()
print(x) #before the change

car["year"] = 2020

print(x) #after the change, Result: (['Ford', 'Mustang', 2020, 'white'])

# To get Keys:Values

x = car.items()
print(x) # Result:  dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 2020), ('color', 'white')])

cars = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

cars["Colors"] = "red" 
print(cars) # Result :  {'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'Colors': 'red'}


print("After Poping: ")
cars.pop("model")
print(cars)

print("After PopItem: ")
cars.popitem()
print(cars)

print("After Del")
del cars["brand"]
print(cars)
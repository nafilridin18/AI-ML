#Dictionaries are used to store data values in key:value pairs.
#A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
#The values in dictionary items can be of any data type

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964, # Duplicate values will overwrite existing values:
  "year": 2020,
  "colors": ["red", "white", "blue"]
}
print(thisdict) 
print(thisdict["brand"]) # Print the "brand" value of the dictionary FORD

print(len(thisdict))

print(type(thisdict)) #From Python's perspective, dictionaries are defined as objects with the data type 'dict

thisdict = dict(name = "John", age = 36, country = "Norway") #It is also possible to use the dict() constructor to make a dictionary.
print(thisdict)

print(thisdict.get("colors",1))

thisdict["math_marks"]= 30 # add

thisdict.update({"english_marks": 40}) #update
print(thisdict)

del thisdict["math_marks"] #delete
print(thisdict) 



# Iterating over Dictionary
dic ={ "name" : "Phitron" , "age": 20 , "address" : "Dhaka" , "numbers":[10,20,30],"age":30}
keys = dic.keys()
print(keys)

dic["math_numebers"] = 30 
print(keys) 

values = dic.values() 
print(values) 

dic["math_numebers"] = 40 
print(values) 

items = dic.items() 
print(items)

# iteration 
for key,value in dic.items():
    print(key,value)
    
#comrehension
square = {x:x**2  for x in range(1,11) if x%2==0}
print(square)

Co_ordinates = [(10,10.5),(20.5,192) , ( 101,102) ]
Locations =["dhaka" , "chattogram" , "sylhet"]

exact_location = {co_or : loc for co_or, loc in zip(Co_ordinates,Locations)}

print(exact_location) 
#Tuple
#From Python's perspective, tuples are defined as objects with the data type 'tuple':
#example1
thistuple = "apple", "banana", "cherry" # Tuples can also be created with or without the parentheses ()
print(thistuple)
#When we say that tuples are ordered, it means that the items have a defined order, and that order will not change.
#Tuples are unchangeable, meaning that we cannot change, add or remove items after the tuple has been created.
print(len(thistuple))
#example2
thistuple = ("apple",) #To create a tuple with only one item, you have to add a comma after the item
print(type(thistuple)) # print tuple type
thistuple = () #epmty tuple
#example3
tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 5, 7, 9, 3)
tuple3 = (True, False, False)
#example4
tuple1 = ("abc", 34, True, 40, "male") #A tuple with strings, integers and boolean values
#example5
thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(thistuple)

#access tuples
#exmple1
thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])
#example2
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])
#example3
thistuple = ("apple", "banana", "cherry")
if "apple" in thistuple:
  print("Yes, 'apple' is in the fruits tuple")
  
#Methods tuple
#index
#example1
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.index(5)
print(x)
#example2
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.index(8, 3, 9) #Searches for the first occurrence of the value 8 between index 3 and 9 (exclusive) and returns its index
print(x)
#count
#example1
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = thistuple.count(5)
print(x)

#update tuples
#we can do every list perations on tuple by converting it into list and then converting it back to tuple
x = ("apple", "banana", "cherry")
y = list(x) #Converts the tuple into a list so that it can be modified
y[1] = "kiwi" 
x = tuple(y) #Converts the list back into a tuple after modification
print(x)

#unpacking tuples
#example1
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits
print(green)
print(yellow)
print(red)
#example2
fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = fruits #The asterisk (*) before 'tropic' allows it to capture all the items in the middle of the tuple, while 'green' and 'red' capture the first and last items respectively.
print(green)
print(tropic)
print(red)

#Loop through a tuple
#loop
thistuple = ("apple", "banana", "cherry")
for x in thistuple:
  print(x)
#for loop
thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
  print(thistuple[i])
#while loop
thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
  print(thistuple[i])
  i = i + 1
  
#join tuples
#example1
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)
#example2
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(mytuple)
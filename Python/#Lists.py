 #Lists
# A list is a collection which is ordered and changeable. In Python lists are written with square brackets.
#example1
list1 = ["abc", 34, True, 40, "male"]
list2 = [True, False, False]
print(list1)
print(list2)
#example2
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist)
print(len(thislist)) 
print(type(thislist))
print(thislist[1])
print(thislist[-1]) #-1 refers to the last item, -2 refers to the second last item etc.
print(thislist[2:5]) # Returns the items from index 2 to 4 (not included)
print(thislist[:4]);print(thislist[2:]) # Returns the items from the beginning to index 3 (not included); Returns the items from index 2 to the end
print(thislist[-4:-1]) # Returns the items from index -4 (included) to index -1 (not included)

#Check if Item Exists
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")

#changing list items
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)

#insert items
#example1
thislist.append("orange")
print(thislist)
#example2
thislist.insert(1, "dragonfruit") # Inserts "dragonfruit" at index 1
print(thislist)
#example3
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

#remove items
#example1
thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana") 
print(thislist)
#example2
thislist.pop(1)
print(thislist)
#example3
thislist.pop() #Removes the last item from the list
print(thislist)
#example4
thislist = ["apple", "banana", "cherry"]
del thislist[0] # Deletes the item at index 0
print(thislist)

#del thislist # Deletes the entire list
#thislist.clear() print(thislist)

#sorting lists
#example1
print(thislist.sort()); print(thislist) # Sorts the list in ascending order (alphabetically for strings, numerically for numbers)
print(thislist.sort(reverse=True)); print(thislist) # Sorts the list in descending order
thislist.reverse() # Reverses the order of the list
print(thislist)
thislist.sort()
print(thislist)
#example2
def myfunc(n):
  return abs(n - 50)
thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)
#example3
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

#for loop
#example1
thislist = ["apple", "banana", "cherry"]
for x in thislist:
  print(x)
#example2
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])
  
#while loop
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1
  
#short hand for loop
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]
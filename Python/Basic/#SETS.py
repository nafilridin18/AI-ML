#SETS
#Set items are unchangeable, but you can remove items and add new items.
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}
thisset =  {"abc", 34, True, 40, "male"}
print(thisset)
print(len(thisset))
print(type(set3))

#Accessing Items
#example1
thisset = {"apple", "banana", "cherry"}
for x in thisset:
  print(x)
#example2
thisset = {"apple", "banana", "cherry"}
print("banana" in thisset)
#example3
thisset = {"apple", "banana", "cherry"}
print("banana" not in thisset)

#adding items
#add()
thisset = {"apple", "banana", "cherry"}
thisset.add("orange")
print(thisset)
#update()
#example1
thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical) #Adds all items from the 'tropical' set to 'thisset'
print(thisset)
#example2
thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]
thisset.update(mylist) #Adds all items from the 'mylist' list to 'thisset'
print(thisset)

#removing items
#remove()
thisset = {"apple", "banana", "cherry"}
thisset.remove("banana")
print(thisset)
#discard()
thisset = {"apple", "banana", "cherry"}
thisset.discard("banana")
print(thisset)
#pop() 
thisset = {"apple", "banana", "cherry"}
x = thisset.pop()
print(x)
print(thisset)
#clear()
thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)
#del
thisset = {"apple", "banana", "cherry"}
del thisset

#joining sets
#union() 
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = set1.union(set2) 
print(set3)

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}
myset = set1 | set2 | set3 |set4 #You can use the | operator instead of the union() set3 = set1 | set2
print(myset)

#update()
set1 = {"a", "b" , "c"}
set2 = {1, 2, 3}
set1.update(set2) # inserts all items from one set into another.
print(set1) 

#Intersection
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.intersection(set2) #Use & to join two sets set3 = set1 & set2
print(set3) #return the common 

# intersection_update()
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.intersection_update(set2) # The method will also keep ONLY the duplicates, but it will change the original set instead of returning a new set.
print(set1)

# Difference
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.difference(set2) #set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.difference(set2) # You can use  set3 = set1 - set2
print(set3) #uncommon valus

#Symmetric Differences
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.symmetric_difference(set2) # You can use the ^ operato set3 = set1 ^ set2
print(set3) # keep only the elements that are NOT present in both sets.

# symmetric_difference_update()
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.symmetric_difference_update(set2) #method to keep the items that are not present in both sets
print(set1) # all unique valus

# Frozen set
# frozenset is an immutable version of a set.
#Like sets, it contains unique, unordered, unchangeable elements.
#Unlike sets, elements cannot be added or removed from a frozenset.
x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))
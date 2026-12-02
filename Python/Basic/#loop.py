#loop
#for loop
thisset = {"apple", "banana", "cherry"}
for x in thisset:
  print(x)
#while loop
thisset = {"apple", "banana", "cherry"}
i = 0
while i < len(thisset):
  print(list(thisset)[i]) # Convert the set to a list to access items by index
  i = i + 1
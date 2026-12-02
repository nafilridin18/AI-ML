# Unpacking multiple values to multiple variables simultaneously
x, y, z = "Orange", "Banana", "Cherry"  
print(x); print(y); print(z)

# Assigning the exact same value to multiple variables at once
x = y = z = "Orange"  
print(x); print(y); print(z)

# Unpacking a list directly into variables
fruits = ["apple", "banana", "cherry"] 
x, y, z = fruits  
print(x); print(y); print(z)
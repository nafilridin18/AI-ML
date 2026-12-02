Output, Concatenation, and Formatting
x, y, z = "Python", "is", "awesome"
print(x, y, z); print(x, y, z)  # Semicolon allows multiple statements on one line; outputs in two separate lines
x, y, z = "Python ", "is ", "joss"
print(x + y + z)  # '+' concatenates strings; trailing spaces are required inside strings to avoid merging words
x = 5; y = 10
print(x + y)  # Addition operator works normally for numbers (outputs 15)
x = 5; y = "John"
print(x, y)  # Commas allow printing mixed data types together smoothly
# print(x + y)  # Error: Cannot use '+' operator with mismatched types (must be the same type)
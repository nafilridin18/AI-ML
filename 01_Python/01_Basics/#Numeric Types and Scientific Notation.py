#Numeric Types and Scientific Notation
x = 1     # int (integer)
y = 2.8   # float (floating point number)
z = 1j    # complex number
print(type(x))  # Outputs data type class of x
print(type(y))  # Outputs data type class of y
print(type(z))  # Outputs data type class of z

# Floats can also represent scientific numbers using 'e' or 'E' to denote powers of 10
x = 35e3   # Evaluates to 35000.0
y = 12E4   # Evaluates to 120000.0
z = -87.7e100
print(type(x)); print(type(y)); print(type(z))
#operators
#arithmetic operators
x = 5
y = 3
print(x + y) # Outputs 8
print(x - y) # Outputs 2
print(x * y) # Outputs 15
print(x / y) # Outputs 1.6666666666666667
print(x % y) # Outputs 2
print(x ** y) #same as 2*2*2*2*2
print(x // y) # the floor division // rounds the result down to the nearest whole number

#assignment operators
x = 5
print(x) # Outputs 5
x += 3 # Adds 3 to x
print(x) # Outputs 8
x -= 3 # Subtracts 3 from x
print(x) # Outputs 5
x *= 3 # Multiplies x by 3
print(x) # Outputs 15
x /= 3 # Divides x by 3
print(x) # Outputs 5.0
x%=3 # Assigns the remainder of x divided by 3 to x
print(x) # Outputs 2
x//=3 # Assigns the floor division of x by 3 to x
print(x) # Outputs 0.0
x=5
x **= 3 # Raises x to the power of 3 and assigns the result to x
print(x) # Outputs 125
x = int(x)  # Cast the float to an integer
x &= 3      # This will now execute successfully # Performs a bitwise AND operation between x and 3 and assigns the result to x
print(x) # Outputs 1
x=5
x |= 3 # Performs a bitwise OR operation between x and 3 and assigns the result to x
print(x) # Outputs 7
x ^= 3 # Performs a bitwise XOR operation between x and 3 and assigns the result to x
print(x) # Outputs 4
x >>= 3 # Performs a right shift operation on x by 3 bits and assigns the result to x
print(x) # Outputs 0
x <<= 3 # Performs a left shift operation on x by 3 bits and assigns the result to x
print(x) # Outputs 0
print(x := 3) # Outputs 3 (walrus operator assigns 3 to x and returns the value)

#Comparison Operators
print(5 == 3) # Outputs False
print(5 != 3) # Outputs True
print(5 > 3) # Outputs True
print(5 < 3) # Outputs False
print(5 >= 3) # Outputs True
print(5 <= 3) # Outputs False

#Logical Operators
print(5 > 3 and 5 < 10) # Outputs True
print(5 > 3 or 5 < 10) # Outputs True
print(not(5 > 3)) # Outputs False

#identity Operators
print(5 is 3) # Outputs False
print(5 is not 3) # Outputs True

#Membership Operators
print(5 in [3, 5, 7]) # Outputs True
print(5 not in [3, 5, 7]) # Outputs False

#Bitwise Operators
x = 5
y = 3
print(x & y) # Outputs 1
print(x | y) # Outputs 7
print(x ^ y) # Outputs 6
print(~x) # Outputs -6
print(x << 2) # Outputs 20
print(x >> 2) # Outputs 1

#Expression Execution
a,b=2,3
txt="@"
print(a*txt*b) # Outputs "@@@@@@"

a,b="2",3
print((a+txt)*b) # Outputs "2@2@2@"
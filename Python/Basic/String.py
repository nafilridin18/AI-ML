#Slice Notation
# Slice notation extracts a portion of a sequence using the syntax: [start:end:step]
b = "Hello, World!"
print(b[2:5])  # Extracts characters from index 2 up to index 5 (exclusive), outputs "llo"

b = "Hello, World!"
print(b[:5])  # Omitting the start index defaults to 0, outputs "Hello"

b = "Hello, World!"
print(b[2:5])  # Extracts characters from index 2 up to index 5 (exclusive), outputs "llo"


# Modify Strings
a = "Hello, World!"
print(a.upper()) # Converts all characters in the string to uppercase

a = "Hello, World!"
print(a.lower()) # Converts all characters in the string to lowercase

a = " Hello, World! "
print(a.strip()) # Removes any leading and trailing whitespace from the string


#Replace String
a = "Hello, World!"
print(a.replace("H", "J")) # Replaces all occurrences of "H" with "J", outputs "Jello, World!"

a = "Hello, World!"
print(a.split(",")) # Splits the string into a list at each comma, outputs ['Hello', ' World!']

#String Concatenation
a = "Hello"
b = "World"
c = a + b
print(c) #Outputs "HelloWorld" (no space between the two strings)

a = "Hello"
b = "World"
c = a + " " + b
print(c) #Outputs "Hello World" (space added between the two strings)


#String Formatting
age = 36
txt = f"My name is John, I am {age}" # Uses f-string formatting to insert the value of 'age' into the string
print(txt)

price = 59
txt = f"The price is {price} dollars"
print(txt)

txt = f"The price is {20 * 59} dollars" 
print(txt)

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)


#Escape Character
txt = "We are the so-called \"Vikings\" from the north." # Uses the backslash to escape the double quotes
txt = 'It\'s alright.' # Uses the backslash to escape the single quote
print(txt) 
txt = "This will insert one \\ (backslash)." # Uses the backslash to escape the backslash itself
print(txt) 
txt = "Hello\nWorld!" # Uses the backslash to insert a newline character
print(txt) 
txt = "Hello\rWorld!" # Uses the backslash to insert a carriage return, which moves the cursor to the beginning of the line
print(txt) 
txt = "Hello\tWorld!" # Uses the backslash to insert a tab character, which adds horizontal spacing
print(txt) 
txt = "Hello \bWorld!" # Uses the backslash to insert a backspace character, which removes the character before it
print(txt) 
txt = "\110\145\154\154\157" # Uses the backslash followed by octal values to represent characters (octal representation of "Hello")
print(txt) 
txt = "\x48\x65\x6c\x6c\x6f" # Uses the backslash followed by hexadecimal values to represent characters (hexadecimal representation of "Hello")
print(txt) 

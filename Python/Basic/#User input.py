#User input
name = input("Enter your name: ") # Prompts the user to enter their name
print("Hello, " + name) # Outputs "Hello, [name]"
print(f"Hello {name}") # Outputs "Hello [name]" using f-string formatting
print("Enter your name again:")
name = input() 
age=int(input("Enter your age: ")) # Prompts the user to enter their age
print("my name is " , name , " and I am " , age , " years old.") 
print("my name is " , name , " and I am " + str(age) , " years old.") 
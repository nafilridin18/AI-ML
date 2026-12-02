#Variable Scope (Global vs. Local)
x = "awesome"  # Global variable accessible everywhere inside and outside functions
def myfunc():
    print("Python is " + x)  # Accessing the global variable inside a function
myfunc()

def myfunc():
    x = "fantastic"  # Local variable restricted strictly to this function's block
    print("Python is " + x)
myfunc()
print("Python is " + x)  # Prints the global variable value ("awesome")

def myfunc():
    global x  # Declaring x explicitly as a global variable inside the scope
    x = 'fantastic'  # Modifying the global variable value from within the function
myfunc()
print('Python is ' + x)  # Outputs 'Python is fantastic' because the global variable was changed

#conditional statements
#if statement
a = 33
b = 200
if b > a:
  print("b is greater than a")
if a > 0:
  print("The number a  is positive")
  
  #if-else statement
  day = 3
if day == 1:
  print("Monday")
elif day == 2:
  print("Tuesday")
elif day == 3:
  print("Wednesday")
elif day == 4:
  print("Thursday")
elif day == 5:
  print("Friday")
elif day == 6:
  print("Saturday")
elif day == 7:
  print("Sunday")

#if-elif-else statement
temperature = 22
if temperature > 30:
  print("It's hot outside!")
elif temperature > 20:
  print("It's warm outside")
elif temperature > 10:
  print("It's cool outside")
else:
  print("It's cold outside!")
  
#Else as Fallback
username = "Emil"
if len(username) > 0:
  print(f"Welcome, {username}!") 
else:
  print("Error: Username cannot be empty")
  
#Short Hand If-Else
#example1
a = 2
b = 330
print("A") if a > b else print("B") #Outputs "B" because a is not greater than b
#example2
a = 10
b = 20
bigger = a if a > b else b # Assigns the larger value between a and b to the variable bigger
print("Bigger is", bigger) 
#example3
a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B") # Outputs "=" because a is equal to b

#combintion of logical operators
age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
  print("Discount applies!")
  
#Nested If Statements
#example1
age = 25
has_license = True

if age >= 18:
  if has_license:
    print("You can drive")
  else:
    print("You need a license")
else:
  print("You are too young to drive")
#example2
score = 85
attendance = 90
submitted = True

if score >= 60:
  if attendance >= 80:
    if submitted:
      print("Pass with good standing")
    else:
      print("Pass but missing assignment")
  else:
    print("Pass but low attendance")
else:
  print("Fail")
  
#pass statement
age = 20
if age < 18:
  pass # TODO: Add underage logic later
else:
  print("Access granted")
  
#practice if-else statement 
a=int(input("Enter a: "))
g=input("Enter gender (M/F): ")
if((a==1 or a==2) and g=="M"):
  print("fee is 100")
elif((a==3 or a==4) and g=="F"):
  print("fee is 200")
elif(a==5 and g=="M"):
  print("fee is 300")
else:
  print("fee is free")
  
#clever if
age=int(input("Enter your age: "))
vote=("yes","no")[age<18] # syntax: (value_if_false, value_if_true)[condition]
print(f"Can you vote? {vote}") # Outputs "Can you vote? yes"

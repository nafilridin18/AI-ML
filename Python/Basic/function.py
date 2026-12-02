#Structure of a function
def welcome_message():
    print("hello user")

def adder(a, b):
    sum_value = a + b
    return sum_value

# Call the welcome function
welcome_message()
# Calculate the math and print the result
m = adder(10, 30) * 5
print(m)


#Different type of argument
def adder(a,b,c) :
  print(f"{a},{b},{c}")
adder(10,30,20)

def adder(*args) :
  for i in args:
    print(i)
adder(10,30,20,40)

def adder(**kwargs):
  for key,value in kwargs.items():
    print(f"{key}: {value}")
adder(a = 10 , b=30 , c = 40 , n_estimator=50)


#Return type
def welcome_message():
  print("hello user")
print(type(welcome_message()))

def adder(a,b) :
  sum = a+b
  return sum
print(type(adder(10,20)))

def adder(a,b) :
  sum = a+b
  return sum
print(type(adder(10.5,20)))

def welcome_message(user="None"):
  return f"hello {user}"
print(type(welcome_message()))


#iterator
s = {10 , 20 , 30 , 40 , 50 }

s_iter = iter(s)
print(next(s_iter))
print(next(s_iter))
print(next(s_iter))
print(next(s_iter))
print(next(s_iter))

for i in s:
    print(i)
    

#generator
lst = [ x for x in range(500) ] # dataset
def data_loader(chunk_size,lst):
    for i in range(0,len(lst),chunk_size):
        yield lst[i:i+chunk_size]

x = data_loader(5,lst)
print(next(x))
print(next(x))


#Lambda, Map and Apply function
import pandas as pd

df = pd.DataFrame({'temperature (F)': [32, 212, 98.6, 68]})
df
df['temperature (C)'] = df['temperature (F)'].apply(lambda x: (x - 32) * 5/9)
df

def adder(a,b) :
  return [a,b]
print(type(adder(10.5,20)))
#unzip
x,y = adder(10.5,20)
print(y)


import pandas as pd
df = pd.DataFrame({'A': [1, 2, 3, 4], 'B': [5, 6, 7, 8]})
df
df['A'] = df['A'].apply(lambda x: x ** 0.5)
df


import pandas as pd
df = pd.DataFrame({'total_spent': [120, 600, 450, 800]})
# Creating a 'High Value' feature on the fly
df['is_high_value'] = df['total_spent'].apply(lambda x: 1 if x > 500 else 0)
df
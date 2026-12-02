numbers = [1, 2, 3, 4, 5, 6]

# Using filter() to select even numbers, and map() with lambda to square them
even_numbers = filter(lambda x: x % 2 == 0, numbers)
squared_evens = list(map(lambda x: x ** 2, even_numbers))

if __name__ == "__main__":
    print(squared_evens)

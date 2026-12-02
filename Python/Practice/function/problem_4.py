def power(base, exponent=2):
    return base ** exponent

if __name__ == "__main__":
    # Sample Input 1: exponent not given -> calculates square (5^2 = 25)
    print(power(5))

    # Sample Input 2: exponent given (5^3 = 125)
    print(power(5, 3))

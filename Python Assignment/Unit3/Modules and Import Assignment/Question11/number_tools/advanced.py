import math

def find_factorial(n):
    return math.factorial(n)

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
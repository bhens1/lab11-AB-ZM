# https://github.com/yourusername/lab11-XX-XX
# Aadi Bhensdadia and Zhendi Ma
import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def logarithm(a, base=math.e):
    if a <= 0:
        raise ValueError("Logarithm undefined for non-positive values")
    return math.log(a, base)

def exp(a):
    return math.exp(a)

def hypotenuse(a, b):
    return math.sqrt(a**2 + b**2)

def square_root(a):
    if a < 0:
        raise ValueError("Square root undefined for negative values")
    return math.sqrt(a)
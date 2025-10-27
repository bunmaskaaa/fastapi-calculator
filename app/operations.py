from math import sqrt

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b

def power(a: float, b: float) -> float:
    return a ** b

def root(a: float) -> float:
    if a < 0:
        raise ValueError("Cannot take square root of a negative number.")
    return sqrt(a)
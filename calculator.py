"""
Simple calculator module
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    """
    Returns division of two numbers.
    Raises ZeroDivisionError when denominator is zero.
    """
    # BUG HERE (intentional)
    return a // b

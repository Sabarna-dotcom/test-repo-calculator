import pytest
from calculator import add, subtract, multiply, divide

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(10, 5) == 5

def test_multiply():
    assert multiply(4, 6) == 24

def test_divide():
    assert divide(5, 2) == 2.5

def test_divide_exact():
    assert divide(8, 2) == 4

def test_divide_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

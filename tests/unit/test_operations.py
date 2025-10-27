import math
import pytest
from app.operations import add, subtract, multiply, divide, power, root

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply():
    assert multiply(2.5, 4) == 10.0

def test_divide_ok():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(1, 0)

def test_power():
    assert power(2, 3) == 8

def test_root_ok():
    assert root(9) == 3

def test_root_negative():
    with pytest.raises(ValueError):
        root(-4)

def test_root_float():
    assert math.isclose(root(2), math.sqrt(2), rel_tol=1e-9)
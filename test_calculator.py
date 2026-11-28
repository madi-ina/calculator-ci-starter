import pytest
from calculator import Calculator

@pytest.fixture
def calc():
    return Calculator()

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5),
    (-1, 1, 0),
    (0, 5, 5),
])
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2),
    (1, 5, -4),
])
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == expected

@pytest.mark.parametrize("a,b,expected", [
    (3, 3, 9),
    (-2, 4, -8),
])
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == expected

def test_divide(calc):
    assert calc.divide(10, 2) == 5

@pytest.mark.parametrize("a,b,expected", [
    (5, 2, 2.5),
    (7, 2, 3.5),
])
def test_divide_float(calc, a, b, expected):
    assert calc.divide(a, b) == expected

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(5, 0)

import pytest
from string_calculator import StringCalculator

sc = StringCalculator()

def test_empty_string_returns_zero():
    assert sc.add("") == 0

def test_single_number():
    assert sc.add("1") == 1

def test_two_numbers():
    assert sc.add("1,5") == 6

def test_multiple_numbers():
    assert sc.add("1,2,3,4") == 10

def test_newline_as_delimiter():
    assert sc.add("1\n2,3") == 6

def test_custom_delimiter():
    assert sc.add("//;\n1;2") == 3

def test_negative_number_raises_exception():
    with pytest.raises(ValueError, match="negative numbers not allowed -2"):
        sc.add("1,-2,3")

def test_multiple_negatives_raise_exception():
    with pytest.raises(ValueError, match="negative numbers not allowed -2,-5"):
        sc.add("1,-2,3,-5")

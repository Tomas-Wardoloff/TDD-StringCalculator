from string_calculator import sumar


def test_empty_string_returns_zero():
    assert sumar("") == 0


def test_number_string():
    assert sumar("1") == 1


def test_two_number_string():
    assert sumar("1,2") == 3


def test_multiple_numbers_string():
    assert sumar("1,2,3,4,5") == 15

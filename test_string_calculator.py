from main import sumar


def test_empty_string_returns_zero():
    assert sumar("") == 0

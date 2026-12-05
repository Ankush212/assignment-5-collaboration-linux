from calculator import add, subtract


def test_add_positive_numbers():
    assert add(10, 5) == 15


def test_add_zero():
    assert add(0, 5) == 5


def test_add_negative_numbers():
    assert add(-5, -3) == -8


def test_subtract_positive_numbers():
    assert subtract(10, 5) == 5


def test_subtract_negative_result():
    assert subtract(10, 15) == -5


def test_subtract_negative_numbers():
    assert subtract(-5, -3) == -2

from core import add


def test_a():
    assert add(2, 3) == 5


def test_impossible():
    assert add(2, 3) == 6

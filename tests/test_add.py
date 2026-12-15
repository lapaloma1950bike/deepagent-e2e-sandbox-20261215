from minicalc import add


def test_add_enteros():
    assert add(2, 3) == 5


def test_add_negativos():
    assert add(-1, 1) == 0

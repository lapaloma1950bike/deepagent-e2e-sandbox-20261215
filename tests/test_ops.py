import pytest

from minicalc import div, mul, sub


def test_sub_enteros():
    assert sub(5, 3) == 2


def test_sub_negativos():
    assert sub(-1, 1) == -2


def test_mul_enteros():
    assert mul(2, 3) == 6


def test_mul_por_cero():
    assert mul(7, 0) == 0


def test_div_enteros():
    assert div(6, 3) == 2


def test_div_no_entera():
    assert div(1, 2) == 0.5


def test_div_entre_cero_lanza_value_error():
    with pytest.raises(ValueError):
        div(1, 0)

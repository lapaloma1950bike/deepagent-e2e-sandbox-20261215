import pytest

from minicalc import cli
from minicalc.cli import main


def test_main_add(capsys):
    assert main(["2", "3", "add"]) == 0
    assert capsys.readouterr().out.strip() == "5"


def test_main_sub(capsys):
    assert main(["5", "3", "sub"]) == 0
    assert capsys.readouterr().out.strip() == "2"


def test_main_mul_con_simbolo(capsys):
    assert main(["4", "2.5", "*"]) == 0
    assert capsys.readouterr().out.strip() == "10.0"


def test_main_div(capsys):
    assert main(["3", "2", "div"]) == 0
    assert capsys.readouterr().out.strip() == "1.5"


def test_main_div_entre_cero(capsys):
    assert main(["1", "0", "div"]) == 2
    capturado = capsys.readouterr()
    assert capturado.out == ""
    assert "no se puede dividir entre 0" in capturado.err


def test_main_operacion_desconocida(capsys):
    assert main(["1", "2", "pow"]) == 2
    capturado = capsys.readouterr()
    assert capturado.out == ""
    assert "operación no válida" in capturado.err


def test_main_numero_invalido(capsys):
    assert main(["uno", "2", "add"]) == 2
    capturado = capsys.readouterr()
    assert capturado.out == ""
    assert "número no válido" in capturado.err


def test_main_argumentos_incorrectos(capsys):
    assert main(["1", "2"]) == 2
    assert "uso:" in capsys.readouterr().err


def test_cli_ejecutable_como_modulo():
    assert callable(cli.main)


def test_parse_number():
    assert cli.parse_number("7") == 7
    assert cli.parse_number("-2.5") == -2.5
    with pytest.raises(ValueError):
        cli.parse_number("x")

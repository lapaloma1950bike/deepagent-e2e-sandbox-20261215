"""Interfaz de línea de comandos de minicalc.

Uso: `python -m minicalc.cli <a> <b> <operación>`, donde la operación es
`add`, `sub`, `mul` o `div` (también se aceptan `+`, `-`, `*` y `/`).
Imprime el resultado por la salida estándar.
"""

import sys

from . import add, div, mul, sub

OPERACIONES = {
    "add": add,
    "+": add,
    "sub": sub,
    "-": sub,
    "mul": mul,
    "*": mul,
    "div": div,
    "/": div,
}


def parse_number(texto):
    """Convierte `texto` en un número (entero si se puede, si no decimal)."""
    try:
        return int(texto)
    except ValueError:
        return float(texto)


def main(argv=None):
    """Ejecuta la calculadora con los argumentos indicados.

    Devuelve 0 si todo va bien y 2 si los argumentos o la operación no son
    válidos (incluida la división entre 0).
    """
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 3:
        print("uso: python -m minicalc.cli <a> <b> <operación>", file=sys.stderr)
        return 2

    texto_a, texto_b, operacion = args
    if operacion not in OPERACIONES:
        print(f"operación no válida: {operacion}", file=sys.stderr)
        return 2

    try:
        a = parse_number(texto_a)
        b = parse_number(texto_b)
    except ValueError:
        print(f"número no válido: {texto_a} {texto_b}", file=sys.stderr)
        return 2

    try:
        resultado = OPERACIONES[operacion](a, b)
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 2

    print(resultado)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

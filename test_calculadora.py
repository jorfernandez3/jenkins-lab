from calculadora import sumar, restar, multiplicar, dividir


def test_sumar_positivos():
    assert sumar(2, 3) == 5


def test_sumar_con_negativo():
    assert sumar(5, -2) == 3

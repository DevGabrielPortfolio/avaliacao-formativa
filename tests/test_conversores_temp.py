import pytest
from conversores_temp import converter_temperatura


def test_converter_0_kelvin_para_celsius():

    resultado = converter_temperatura(0, "kelvin", "celsius")

    assert resultado == -273


def test_converter_273_kelvin_para_celsius():

    resultado = converter_temperatura(273, "kelvin", "celsius")

    assert resultado == 0


def test_converter_200_kelvin_para_fahrenheit():

    resultado = converter_temperatura(200, "kelvin", "fahrenheit")

    assert resultado == -99.4


def test_converter_273_kelvin_para_fahrenheit():

    resultado = converter_temperatura(273, "kelvin", "fahrenheit")

    assert resultado == 32


def test_converter_0_celsius_para_kelvin():

    resultado = converter_temperatura(0, "celsius", "kelvin")

    assert resultado == 273


def test_converter_273_celsius_para_kelvin():

    resultado = converter_temperatura(273, "celsius", "kelvin")

    assert resultado == 546


def test_converter_0_celsius_para_fahrenheit():

    resultado = converter_temperatura(0, "celsius", "fahrenheit")

    assert resultado == 32


def test_converter_275_celsius_para_fahrenheit():

    resultado = converter_temperatura(275, "celsius", "fahrenheit")

    assert resultado == 527



def test_converter_275_fahrenheit_para_celsius():

    resultado = converter_temperatura(275, "fahrenheit", "celsius")

    assert resultado == 135


def test_converter_392_fahrenheit_para_celsius():

    resultado = converter_temperatura(392, "fahrenheit", "celsius")

    assert resultado == 200


def test_converter_50_fahrenheit_para_kelvin():

    resultado = converter_temperatura(50, "fahrenheit", "kelvin")

    assert resultado == 283


def test_converter_392_fahrenheit_para_kelvin():

    resultado = converter_temperatura(392, "fahrenheit", "kelvin")

    assert resultado == 473



def test_invalido():
    with pytest.raises(ValueError, match="Escala de temperatura inválida"):
        converter_temperatura(0, "faentj", "celsius")



def test_invalido2():
    with pytest.raises(ValueError, match="Temperatura em Kelvin não pode ser negativa"):
        converter_temperatura(-1, "kelvin", "celsius")


def escalas_iguais():
    resutado = converter_temperatura(50, "kelvin", "kelvin")

    assert resutado == 50
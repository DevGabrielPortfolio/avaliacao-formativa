def converter_temperatura(valor, de_escala, para_escala):

    de_escala = de_escala.upper()
    para_escala = para_escala.upper()


    if de_escala == para_escala:
        return valor
    

    escalas_validas = {"CELSIUS", "FAHRENHEIT", "KELVIN"}


    if de_escala not in escalas_validas or para_escala not in escalas_validas:
        raise ValueError("Escala de temperatura inválida")


    if de_escala == "KELVIN" and valor < 0:
        raise ValueError("Temperatura em Kelvin não pode ser negativa")


    def para_celsius(valor, escala):
        if escala == "CELSIUS":
            return valor
        elif escala == "FAHRENHEIT":
            return (valor - 32) / 1.8
        elif escala == "KELVIN":
            return valor - 273


    def de_celsius(valor, escala):
        if escala == "CELSIUS":
            return valor
        elif escala == "FAHRENHEIT":
            return (valor * 1.8) + 32
        elif escala == "KELVIN":
            return valor + 273

    valor_em_celsius = para_celsius(valor, de_escala)
    valor_convertido = de_celsius(valor_em_celsius, para_escala)

    return valor_convertido

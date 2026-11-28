
import math


# Função utilizada pelos servidores TCP e UDP
# para realizar as operações matemáticas.
def calcular(mensagem):

    # 1. Separando as informações recebidas
    partes = mensagem.split("|")

    if len(partes) != 4 or partes[0] != "CALC":
        return "ERRO|MENSAGEM_INVALIDA"

    operacao = partes[1]

    # 2. Convertendo os números recebidos
    try:

        numero1 = float(partes[2])
        numero2 = float(partes[3])

    except ValueError:

        return "ERRO|NUMEROS_INVALIDOS"

    # Verificando se os números são finitos.
    if not math.isfinite(numero1) or not math.isfinite(numero2):

        return "ERRO|NUMEROS_INVALIDOS"

    # 3. Realizando a operação matemática
    if operacao == "+":
        resultado = numero1 + numero2

    elif operacao == "-":
        resultado = numero1 - numero2

    elif operacao == "*":
        resultado = numero1 * numero2

    elif operacao == "/":

        # Tratando a divisão por zero.
        if numero2 == 0:
            return "ERRO|DIVISAO_POR_ZERO"

        resultado = numero1 / numero2

    else:
        return "ERRO|OPERACAO_INVALIDA"

    # Verificando se o resultado pode ser representado.
    if not math.isfinite(resultado):

        return "ERRO|RESULTADO_INVALIDO"

    # 4. Retornando o resultado
    return f"OK|{resultado}"

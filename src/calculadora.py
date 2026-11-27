
# Função utilizada pelos servidores TCP e UDP
# para realizar as operações matemáticas.
def calcular(mensagem):

    # 1. Separando as informações recebidas do cliente
    partes = mensagem.split("|")

    # Verificando se a mensagem possui o formato esperado.
    if len(partes) != 4 or partes[0] != "CALC":
        return "ERRO|MENSAGEM_INVALIDA"

    operacao = partes[1]

    # 2. Convertendo os números recebidos de texto para float
    try:
        numero1 = float(partes[2])
        numero2 = float(partes[3])

    except ValueError:
        return "ERRO|NUMEROS_INVALIDOS"

    # 3. Realizando a operação solicitada pelo cliente
    if operacao == "+":
        resultado = numero1 + numero2

    elif operacao == "-":
        resultado = numero1 - numero2

    elif operacao == "*":
        resultado = numero1 * numero2

    elif operacao == "/":

        # Não é possível realizar uma divisão por zero.
        if numero2 == 0:
            return "ERRO|DIVISAO_POR_ZERO"

        resultado = numero1 / numero2

    else:
        return "ERRO|OPERACAO_INVALIDA"

    # 4. Retornando o resultado da operação
    return f"OK|{resultado}"

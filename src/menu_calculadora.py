
# Função responsável por mostrar o menu
# e montar a solicitação que será enviada ao servidor.
def montar_solicitacao(protocolo):

    print("\n================================")
    print("            NETCALC")
    print("       Calculadora remota")
    print("================================")
    print(f"Protocolo utilizado: {protocolo}")

    print("\n[1] Adição")
    print("[2] Subtração")
    print("[3] Multiplicação")
    print("[4] Divisão")
    print("[0] Sair")

    # Associando cada opção à sua operação matemática.
    operacoes = {
        "1": "+",
        "2": "-",
        "3": "*",
        "4": "/"
    }

    # Continua mostrando as opções até receber uma válida.
    while True:

        opcao = input("\nEscolha uma opção: ")

        if opcao == "0":
            return None

        if opcao in operacoes:
            break

        print("Opção inválida! Tente novamente.")

    operacao = operacoes[opcao]

    # Recebendo os números informados pelo usuário.
    while True:

        try:
            numero1 = float(input("Primeiro número: "))
            numero2 = float(input("Segundo número: "))
            break

        except ValueError:
            print("Digite números válidos!")

    # Montando a mensagem no formato definido para a aplicação.
    return f"CALC|{operacao}|{numero1}|{numero2}"


# Função responsável por mostrar a resposta do servidor.
def mostrar_resposta(resposta):

    partes = resposta.split("|", 1)

    print("\n--------------------------------")

    if len(partes) != 2:
        print("Resposta inválida do servidor.")

    elif partes[0] == "OK":
        print(f"Resultado: {partes[1]}")

    elif partes[0] == "ERRO":
        print(f"Erro: {partes[1]}")

    else:
        print("Resposta desconhecida.")

    print("--------------------------------")

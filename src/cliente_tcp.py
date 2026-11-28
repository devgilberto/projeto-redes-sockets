
import socket
from consulta_servico import consultar_servico
from menu_calculadora import montar_solicitacao, mostrar_resposta
from protocolo import enviar_mensagem, receber_mensagem
import time

# Mantendo a calculadora funcionando até o usuário escolher sair.
while True:

    # 1. Mostrando o menu e montando a solicitação
    mensagem = montar_solicitacao("TCP")

    # Caso o usuário escolha a opção 0.
    if mensagem is None:
        print("Cliente TCP encerrado!")
        break

    # 2. Consultando o Name Server antes de enviar a operação
    servico = consultar_servico("calculadora_tcp")

    if servico is None:
        print("Não foi possível localizar o serviço TCP.")
        continue

    HOST, PORTA, protocolo = servico

    if protocolo != "TCP":
        print("O serviço encontrado não utiliza TCP.")
        continue

    # 3. Criando um socket para realizar a operação
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:

        cliente.settimeout(5)

        # 4. Conectando ao servidor localizado
        cliente.connect((HOST, PORTA))

        # 5. Enviando a operação matemática
        print("\nEnviando operação ao servidor...")

        # Registrando o instante antes do envio.
        inicio = time.perf_counter()

        enviar_mensagem(cliente, mensagem)

        # 6. Recebendo a resposta completa.
        resposta = receber_mensagem(cliente)

        # Registrando o instante após o recebimento.
        fim = time.perf_counter()

        # Calculando o tempo de resposta em milissegundos.
        tempo_resposta = (fim - inicio) * 1000

        mostrar_resposta(resposta)

        print(f"Tempo de resposta TCP: {tempo_resposta:.4f} ms")

    except (OSError, ValueError) as erro:

        print("Erro na comunicação TCP:", erro)

    finally:

        # 7. Encerrando a conexão utilizada nessa operação
        cliente.close()

    input("\nPressione Enter para continuar...")

import socket
from consulta_servico import consultar_servico
from menu_calculadora import montar_solicitacao, mostrar_resposta
import time

# Mantendo a calculadora funcionando até o usuário escolher sair.
while True:

    # 1. Mostrando o menu e montando a solicitação
    mensagem = montar_solicitacao("UDP")

    if mensagem is None:
        print("Cliente UDP encerrado!")
        break

    # 2. Consultando o Name Server antes de enviar a operação
    servico = consultar_servico("calculadora_udp")

    if servico is None:
        print("Não foi possível localizar o serviço UDP.")
        continue

    HOST, PORTA, protocolo = servico

    if protocolo != "UDP":
        print("O serviço encontrado não utiliza UDP.")
        continue

    # 3. Criando o socket UDP
    cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:

        cliente.settimeout(5)

        # 4. Enviando a operação ao servidor localizado
        print("\nEnviando operação ao servidor...")

        # Registrando o instante antes do envio.
        inicio = time.perf_counter()

        cliente.sendto(mensagem.encode("utf-8"), (HOST, PORTA))

        # 5. Recebendo a resposta do servidor.
        dados, endereco = cliente.recvfrom(1024)

        # Registrando o instante após o recebimento.
        fim = time.perf_counter()

        resposta = dados.decode("utf-8")

        # Calculando o tempo de resposta em milissegundos.
        tempo_resposta = (fim - inicio) * 1000

        mostrar_resposta(resposta)

        print(f"Tempo de resposta UDP: {tempo_resposta:.4f} ms")

    except OSError as erro:

        print("Erro na comunicação UDP:", erro)

    finally:

        # 6. Encerrando o socket utilizado nessa operação
        cliente.close()

    input("\nPressione Enter para continuar...")
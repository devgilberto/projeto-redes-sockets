
import socket
from consulta_servico import consultar_servico
from menu_calculadora import montar_solicitacao, mostrar_resposta

# 1. Consultando o Name Server
servico = consultar_servico("calculadora_udp")

if servico is None:
    raise SystemExit("Não foi possível iniciar o cliente UDP.")

HOST, PORTA, protocolo = servico

if protocolo != "UDP":
    raise SystemExit("O serviço encontrado não utiliza UDP.")

# 2. Mostrando o menu e montando a solicitação
mensagem = montar_solicitacao("UDP")

if mensagem is None:
    raise SystemExit("Cliente encerrado!")

# 3. Criando o socket UDP
cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:

    # Evita que o cliente espere indefinidamente pela resposta.
    cliente.settimeout(5)

    # 4. Enviando a operação matemática
    print("\nEnviando operação ao servidor...")

    cliente.sendto(mensagem.encode("utf-8"), (HOST, PORTA))

    # 5. Recebendo o resultado
    dados, endereco = cliente.recvfrom(1024)

    resposta = dados.decode("utf-8")

    mostrar_resposta(resposta)

except OSError as erro:

    print("Erro na comunicação UDP:", erro)

finally:

    # 6. Encerrando o socket
    cliente.close()

    print("Cliente encerrado!")

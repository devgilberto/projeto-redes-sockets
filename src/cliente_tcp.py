
import socket
from consulta_servico import consultar_servico
from menu_calculadora import montar_solicitacao, mostrar_resposta

# 1. Consultando o Name Server
servico = consultar_servico("calculadora_tcp")

if servico is None:
    raise SystemExit("Não foi possível iniciar o cliente TCP.")

HOST, PORTA, protocolo = servico

if protocolo != "TCP":
    raise SystemExit("O serviço encontrado não utiliza TCP.")

# 2. Mostrando o menu e montando a solicitação
mensagem = montar_solicitacao("TCP")

# Caso o usuário escolha sair pelo menu.
if mensagem is None:
    raise SystemExit("Cliente encerrado!")

# 3. Criando o socket TCP
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:

    cliente.settimeout(5)

    # 4. Conectando ao servidor localizado
    cliente.connect((HOST, PORTA))

    # 5. Enviando a operação matemática
    print("\nEnviando operação ao servidor...")

    cliente.sendall(mensagem.encode("utf-8"))

    # 6. Recebendo o resultado
    resposta = cliente.recv(1024).decode("utf-8")

    mostrar_resposta(resposta)

except OSError as erro:

    print("Erro na comunicação TCP:", erro)

finally:

    # 7. Encerrando a conexão
    cliente.close()

    print("Conexão encerrada!")

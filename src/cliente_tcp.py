
import socket
from consulta_servico import consultar_servico

# 1. Consultando o Name Server para localizar o serviço TCP
servico = consultar_servico("calculadora_tcp")

# Caso o serviço não seja encontrado, o cliente será encerrado.
if servico is None:
    raise SystemExit("Não foi possível iniciar o cliente TCP.")

# Obtendo as informações retornadas pelo Name Server.
HOST, PORTA, protocolo = servico

# Verificando se o serviço encontrado utiliza TCP.
if protocolo != "TCP":
    raise SystemExit("O serviço encontrado não utiliza TCP.")

# 2. Criando o socket TCP
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:

    # Definindo um tempo limite para as operações do socket.
    cliente.settimeout(5)

    # 3. Conectando ao servidor localizado
    cliente.connect((HOST, PORTA))

    print("Conectado ao servidor TCP!")

    # 4. Enviando uma mensagem
    mensagem = "Olá, servidor!"
    cliente.sendall(mensagem.encode("utf-8"))

    # 5. Recebendo a resposta do servidor
    resposta = cliente.recv(1024).decode("utf-8")

    print(f"Resposta do servidor: {resposta}")

except OSError as erro:

    # Tratando possíveis erros de comunicação.
    print("Erro na comunicação TCP:", erro)

finally:

    # 6. Encerrando a conexão
    cliente.close()

    print("Conexão encerrada!")

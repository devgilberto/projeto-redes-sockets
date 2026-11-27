
import socket
from consulta_servico import consultar_servico

# 1. Consultando o Name Server para localizar o serviço UDP
servico = consultar_servico("calculadora_udp")

# Caso o serviço não seja encontrado, o cliente será encerrado.
if servico is None:
    raise SystemExit("Não foi possível iniciar o cliente UDP.")

# Obtendo as informações retornadas pelo Name Server.
HOST, PORTA, protocolo = servico

# Verificando se o serviço encontrado utiliza UDP.
if protocolo != "UDP":
    raise SystemExit("O serviço encontrado não utiliza UDP.")

# 2. Criando o socket UDP
cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:

    # Evita que o cliente fique esperando uma resposta indefinidamente.
    cliente.settimeout(5)

    print("Cliente UDP iniciado!")

    # 3. Preparando a mensagem
    mensagem = "Olá, servidor! Esta é minha primeira mensagem UDP."

    # 4. Enviando o datagrama ao servidor localizado
    cliente.sendto(mensagem.encode("utf-8"), (HOST, PORTA))

    # 5. Recebendo a resposta
    resposta, endereco = cliente.recvfrom(1024)

    resposta = resposta.decode("utf-8")

    print(f"Resposta do servidor: {resposta}")

except OSError as erro:

    # Tratando possíveis erros de comunicação.
    print("Erro na comunicação UDP:", erro)

finally:

    # 6. Encerrando o socket
    cliente.close()

    print("Cliente encerrado!")


import socket
from registro_servico import registrar_servico
from calculadora import calcular

# 1. Endereço IP e porta do servidor UDP
HOST = "127.0.0.1"
PORTA = 5002

# 2. Criando o socket UDP
servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# 3. Associando o socket ao endereço e à porta
servidor.bind((HOST, PORTA))

# Registrando o serviço no Name Server.
# OBS: o registro é feito via TCP.
if not registrar_servico("calculadora_udp", HOST, PORTA, "UDP"):
    servidor.close()
    raise SystemExit("Não foi possível iniciar o serviço UDP.")

print("Servidor NetCalc UDP iniciado!")
print(f"Aguardando datagramas em {HOST}:{PORTA}...")

# 4. Recebendo a solicitação e o endereço do cliente
dados, endereco = servidor.recvfrom(1024)

mensagem = dados.decode("utf-8")

print(f"Cliente: {endereco}")
print(f"Solicitação recebida: {mensagem}")

# 5. Realizando a operação matemática
resposta = calcular(mensagem)

print(f"Resposta enviada: {resposta}")

# 6. Enviando o resultado ao endereço do cliente
servidor.sendto(resposta.encode("utf-8"), endereco)

# 7. Encerrando o socket
servidor.close()

print("Servidor UDP encerrado!")

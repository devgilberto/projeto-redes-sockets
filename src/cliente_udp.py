
import socket

# 1. Definindo o endereço e a porta do servidor
HOST = "127.0.0.1"
PORTA = 5002

# 2. Criando o socket UDP
cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Cliente UDP iniciado!")

# 3. Preparando a mensagem
mensagem = "Olá, servidor! Esta é minha primeira mensagem UDP."

# 4. Enviando o datagrama
cliente.sendto(mensagem.encode("utf-8"), (HOST, PORTA))

# 5. Recebendo a resposta
resposta, endereco = cliente.recvfrom(1024)

resposta = resposta.decode("utf-8")

print(f"Resposta do servidor: {resposta}")

# 6. Encerrando o socket
cliente.close()

print("Cliente encerrado!")

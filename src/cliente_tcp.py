
import socket

# 1. Definindo o endereço e a porta do servidor
HOST = "127.0.0.1"
PORTA = 5001

# 2. Criando o socket TCP
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 3. Conectando ao servidor
cliente.connect((HOST, PORTA))

print("Conectado ao servidor TCP!")

# 4. Enviando uma mensagem
mensagem = "Olá, servidor!"
cliente.sendall(mensagem.encode("utf-8"))

# 5. Recebendo a resposta do servidor
resposta = cliente.recv(1024).decode("utf-8")

print(f"Resposta do servidor: {resposta}")

# 6. Encerrando a conexão
cliente.close()

print("Conexão encerrada!")

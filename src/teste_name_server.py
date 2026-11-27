
import socket

HOST = "127.0.0.1"
PORTA = 5000


# Funcao para conversar com o Name Server
def enviar_solicitacao(mensagem):

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    cliente.connect((HOST, PORTA))

    cliente.sendall(mensagem.encode("utf-8"))

    resposta = cliente.recv(1024).decode("utf-8")

    cliente.close()

    return resposta


# 3. Consultando o servico TCP
print("\nConsultando servico TCP...")

print(enviar_solicitacao("CONSULTAR|calculadora_tcp"))

# 4. Consultando o servico UDP
print("\nConsultando servico UDP...")

print(enviar_solicitacao("CONSULTAR|calculadora_udp"))


# 5. Consultando um servico inexistente
print("\nConsultando servico inexistente...")

resposta = enviar_solicitacao("CONSULTAR|pagamentos")


# Registramos um serviço TCP.
# Registramos um serviço UDP.
# Consultamos o serviço TCP.
# Consultamos o serviço UDP.
# Consultamos um serviço que não existe.

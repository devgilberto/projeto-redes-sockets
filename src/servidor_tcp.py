
import socket
from registro_servico import registrar_servico
from calculadora import calcular

# 1. Endereço IP e porta do servidor TCP
HOST = "127.0.0.1"
PORTA = 5001

# 2. Criando o socket TCP
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 3. Associando o socket ao endereço e à porta
servidor.bind((HOST, PORTA))

# 4. Colocando o servidor em modo de escuta
servidor.listen()

# Registrando o serviço no Name Server.
if not registrar_servico("calculadora_tcp", HOST, PORTA, "TCP"):
    servidor.close()
    raise SystemExit("Não foi possível iniciar o serviço TCP.")

print("Servidor NetCalc TCP iniciado!")
print(f"Aguardando conexões em {HOST}:{PORTA}...")

# 5. Aceitando a conexão do cliente
conexao, endereco = servidor.accept()

print(f"Cliente conectado: {endereco}")

# 6. Recebendo a solicitação do cliente
mensagem = conexao.recv(1024).decode("utf-8")

print(f"Solicitação recebida: {mensagem}")

# 7. Realizando a operação matemática
resposta = calcular(mensagem)

print(f"Resposta enviada: {resposta}")

# 8. Enviando o resultado ao cliente
conexao.sendall(resposta.encode("utf-8"))

# 9. Encerrando a conexão e o servidor
conexao.close()
servidor.close()

print("Servidor TCP encerrado!")


import socket
from registro_servico import registrar_servico

# 1. Definindo o IP (local) e a porta do servidor
HOST = "127.0.0.1"
PORTA = 5001

# 2. Criando o socket TCP
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 3. Associando o socket ao IP e porta
servidor.bind((HOST, PORTA))

# 4. Colocando o servidor para aguardar conexões
servidor.listen()

if not registrar_servico("calculadora_tcp", HOST, PORTA, "TCP"):
    servidor.close()
    raise SystemExit("Não foi possível iniciar o serviço TCP.")

print("Servidor TCP iniciado!")
print(f"Aguardando conexões em {HOST}:{PORTA}...")

# 5. Aceitando a conexão do cliente
conexao, endereco = servidor.accept()

print(f"Cliente conectado: {endereco}")

# 6. Recebendo a mensagem do cliente
mensagem = conexao.recv(1024).decode("utf-8")
#OBS: Recebe ate 1024 bytes na chamada + transforma os bytes recebidos em texto com decode

print(f"Mensagem recebida: {mensagem}")

# 7. Enviando uma resposta ao cliente
resposta = "Olá, cliente! Recebi sua mensagem"
conexao.sendall(resposta.encode("utf-8"))

# 8. Encerrando a conexão
conexao.close()
servidor.close()

print("Conexão encerrada!")

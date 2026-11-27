
import socket
from registro_servico import registrar_servico

# 1. Definindo o endereço e a porta do servidor
HOST = "127.0.0.1"
PORTA = 5002

# 2. Criando o socket UDP
servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# 3. Associando o socket ao IP e à porta
servidor.bind((HOST, PORTA))

if not registrar_servico("calculadora_udp", HOST, PORTA, "UDP"):
    servidor.close()
    raise SystemExit("Não foi possível iniciar o serviço UDP.")

print("Servidor UDP iniciado!")
print(f"Aguardando mensagens em {HOST}:{PORTA}...")

# 4. Recebendo um datagrama do cliente
mensagem, endereco = servidor.recvfrom(1024)

mensagem = mensagem.decode("utf-8")

print(f"Cliente: {endereco}")
print(f"Mensagem recebida: {mensagem}")

# 5. Enviando uma resposta ao cliente
resposta = "Olá, cliente! Recebi sua mensagem via UDP."

servidor.sendto(resposta.encode("utf-8"), endereco)

# 6. Encerrando o socket
servidor.close()

print("Servidor encerrado!")

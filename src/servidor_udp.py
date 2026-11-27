
import socket
import threading
from registro_servico import registrar_servico
from calculadora import calcular

# 1. Endereço IP e porta do servidor UDP
HOST = "127.0.0.1"
PORTA = 5002

# Função responsável por processar cada datagrama recebido.
def atender_cliente(dados, endereco):

    try:

        # 2. Transformando os bytes recebidos em texto
        mensagem = dados.decode("utf-8")

        print(f"Cliente: {endereco}")
        print(f"Solicitação recebida: {mensagem}")

        # 3. Realizando a operação matemática
        resposta = calcular(mensagem)

        # 4. Enviando o resultado ao endereço do cliente
        servidor.sendto(resposta.encode("utf-8"), endereco)

        print(f"Resposta enviada: {resposta}")

    except (OSError, UnicodeError) as erro:

        print("Erro no atendimento UDP:", erro)

# 5. Criando o socket UDP
servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

servidor.bind((HOST, PORTA))

# Registrando o serviço UDP no Name Server.
# OBS: o registro continua sendo realizado via TCP.
if not registrar_servico("calculadora_udp", HOST, PORTA, "UDP"):
    servidor.close()
    raise SystemExit("Não foi possível iniciar o serviço UDP.")

print("Servidor NetCalc UDP iniciado!")
print(f"Aguardando datagramas em {HOST}:{PORTA}...")

try:

    # 6. Mantendo o servidor aguardando novos datagramas
    while True:

        dados, endereco = servidor.recvfrom(1024)

        # Cada solicitação será processada por uma thread.
        thread = threading.Thread(
            target=atender_cliente,
            args=(dados, endereco),
            daemon=True
        )

        thread.start()

except KeyboardInterrupt:

    print("\nServidor UDP encerrado!")

finally:

    servidor.close()
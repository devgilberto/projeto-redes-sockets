
import socket
import threading
from registro_servico import registrar_servico
from calculadora import calcular
from protocolo import enviar_mensagem, receber_mensagem

# 1. Endereço IP e porta do servidor TCP
HOST = "127.0.0.1"
PORTA = 5001

# Função responsável por atender cada cliente TCP.
def atender_cliente(conexao, endereco):

    try:

        conexao.settimeout(5)

        print(f"Cliente conectado: {endereco}")

        # 2. Recebendo a solicitação completa do cliente.
        mensagem = receber_mensagem(conexao)

        print(f"Solicitação recebida: {mensagem}")

        # 3. Realizando a operação matemática
        resposta = calcular(mensagem)

        # 4. Enviando a resposta com a indicação de fim da mensagem.
        enviar_mensagem(conexao, resposta)

        print(f"Resposta enviada: {resposta}")

    except (OSError, ValueError) as erro:

        print("Erro no atendimento TCP:", erro)
        
    finally:

        # Encerra apenas a conexão com esse cliente.
        conexao.close()

        print(f"Conexão encerrada: {endereco}")

# 5. Criando o socket TCP
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

servidor.bind((HOST, PORTA))
servidor.listen()

# Registrando o serviço no Name Server.
if not registrar_servico("calculadora_tcp", HOST, PORTA, "TCP"):
    servidor.close()
    raise SystemExit("Não foi possível iniciar o serviço TCP.")

print("Servidor NetCalc TCP iniciado!")
print(f"Aguardando conexões em {HOST}:{PORTA}...")

try:

    # 6. Mantendo o servidor aguardando novas conexões
    while True:

        conexao, endereco = servidor.accept()

        # Cada conexão será atendida por uma thread.
        thread = threading.Thread(
            target=atender_cliente,
            args=(conexao, endereco),
            daemon=True
        )

        thread.start()

except KeyboardInterrupt:

    print("\nServidor TCP encerrado!")

finally:

    servidor.close()
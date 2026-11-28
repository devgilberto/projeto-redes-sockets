
import socket
from protocolo import enviar_mensagem, receber_mensagem

HOST_NAME_SERVER = "127.0.0.1"
PORTA_NAME_SERVER = 5000


def registrar_servico(nome, ip, porta, protocolo):

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.settimeout(5)

        cliente.connect((HOST_NAME_SERVER, PORTA_NAME_SERVER))

        mensagem = f"REGISTRAR|{nome}|{ip}|{porta}|{protocolo}"

        # Enviando o registro e recebendo a resposta completa.
        enviar_mensagem(cliente, mensagem)

        resposta = receber_mensagem(cliente)

        print("Registro no Name Server:", resposta)

        return resposta == "OK|SERVICO_REGISTRADO"

    except (OSError, ValueError) as erro:
        print("Erro ao registrar serviço:", erro)
        return False

    finally:
        cliente.close()

# Ela cria uma conexão TCP com o Name Server, envia uma mensagem de registro, recebe a resposta e encerra a conexão.

# O settimeout(5) evita que o socket fique esperando indefinidamente caso haja algum problema na comunicação.

# O try, except e finally permitem tratar erros de comunicação e garantir o fechamento do socket.

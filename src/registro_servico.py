
import socket

HOST_NAME_SERVER = "127.0.0.1"
PORTA_NAME_SERVER = 5000


def registrar_servico(nome, ip, porta, protocolo):

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        cliente.settimeout(5)

        cliente.connect((HOST_NAME_SERVER, PORTA_NAME_SERVER))

        mensagem = f"REGISTRAR|{nome}|{ip}|{porta}|{protocolo}"

        cliente.sendall(mensagem.encode("utf-8"))

        resposta = cliente.recv(1024).decode("utf-8")

        print("Registro no Name Server:", resposta)

        return resposta == "OK|SERVICO_REGISTRADO"

    except OSError as erro:
        print("Erro ao registrar serviço:", erro)
        return False

    finally:
        cliente.close()

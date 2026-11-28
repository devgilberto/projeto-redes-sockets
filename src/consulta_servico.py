
import socket
from protocolo import enviar_mensagem, receber_mensagem

# 1. Endereço e porta do Name Server
HOST_NAME_SERVER = "127.0.0.1"
PORTA_NAME_SERVER = 5000


# Função utilizada pelos clientes TCP e UDP para localizar um serviço.
def consultar_servico(nome):

    # 2. Criando um socket TCP para comunicar com o Name Server
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:

        # Evita que o cliente fique esperando indefinidamente.
        cliente.settimeout(5)

        # 3. Conectando ao Name Server
        cliente.connect((HOST_NAME_SERVER, PORTA_NAME_SERVER))

        # 4. Montando e enviando a consulta ao Name Server.
        mensagem = f"CONSULTAR|{nome}"
        enviar_mensagem(cliente, mensagem)

        # 5. Recebendo a resposta completa.
        resposta = receber_mensagem(cliente)

        # Separando as informações recebidas pelo caractere "|".
        partes = resposta.split("|")

        # 6. Verificando se o serviço foi encontrado
        if partes[0] == "OK" and len(partes) == 4:

            ip = partes[1]
            porta = int(partes[2])
            protocolo = partes[3]

            print(f"Serviço encontrado: {nome}")
            print(f"IP: {ip} | Porta: {porta} | Protocolo: {protocolo}")

            return ip, porta, protocolo

        else:

            print(f"Não foi possível localizar o serviço: {nome}")
            print(f"Resposta do Name Server: {resposta}")

            return None

    except (OSError, ValueError) as erro:

        # Tratando possíveis erros durante a consulta.
        print("Erro ao consultar serviço:", erro)
        return None

    finally:

        # Fecha o socket utilizado na consulta.
        cliente.close()

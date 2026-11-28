
import socket
from protocolo import enviar_mensagem, receber_mensagem

# Endereço e porta do Name Server.
HOST = "127.0.0.1"
PORTA = 5000


# Função utilizada para enviar solicitações de teste.
def testar_solicitacao(mensagem):

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:

        cliente.settimeout(5)

        cliente.connect((HOST, PORTA))

        enviar_mensagem(cliente, mensagem)

        resposta = receber_mensagem(cliente)

        print(f"\nSolicitação: {mensagem}")
        print(f"Resposta: {resposta}")

    except (OSError, ValueError) as erro:

        print("Erro durante o teste:", erro)

    finally:

        cliente.close()


print("================================")
print("      TESTES DO NAME SERVER")
print("================================")

# 1. Consultando serviços registrados.
testar_solicitacao("CONSULTAR|calculadora_tcp")
testar_solicitacao("CONSULTAR|calculadora_udp")

# 2. Consultando um serviço inexistente.
testar_solicitacao("CONSULTAR|pagamentos")

# 3. Tentando registrar um IP inválido.
testar_solicitacao(
    "REGISTRAR|teste|999.999.999.999|5003|TCP"
)

# 4. Tentando registrar uma porta inválida.
testar_solicitacao(
    "REGISTRAR|teste|127.0.0.1|80000|TCP"
)

# 5. Tentando registrar um protocolo inválido.
testar_solicitacao(
    "REGISTRAR|teste|127.0.0.1|5003|ABC"
)

# 6. Enviando uma mensagem fora do formato.
testar_solicitacao("TESTE_INVALIDO")

# 7. Verificando se o serviço inválido não foi registrado.
testar_solicitacao("CONSULTAR|teste")

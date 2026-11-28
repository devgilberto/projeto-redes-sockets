
import socket
import threading
import ipaddress
from protocolo import enviar_mensagem, receber_mensagem

# 1. Configurações do Name Server
HOST = "127.0.0.1"
PORTA = 5000

# Dicionário que armazena os serviços registrados.
servicos = {}

# Controlando o acesso ao dicionário pelas threads.
lock = threading.Lock()


# Função responsável por validar os dados de um registro.
def validar_registro(nome, ip, porta, protocolo):

    # O nome do serviço não pode estar vazio.
    if not nome.strip():
        return False

    # Verificando se o endereço IPv4 é válido.
    try:
        ipaddress.IPv4Address(ip)

    except ValueError:
        return False

    # Utilizando portas não privilegiadas.
    if not 1024 <= porta <= 65535:
        return False

    # Aceitando apenas os protocolos utilizados no projeto.
    if protocolo not in ("TCP", "UDP"):
        return False

    return True


# Função responsável por atender cada conexão recebida.
def atender_cliente(conexao, endereco):

    try:

        conexao.settimeout(5)

        # 2. Recebendo a mensagem completa
        mensagem = receber_mensagem(conexao)

        partes = mensagem.split("|")
        operacao = partes[0]

        # 3. Registrando um serviço
        if operacao == "REGISTRAR" and len(partes) == 5:

            nome = partes[1]
            ip = partes[2]
            porta = int(partes[3])
            protocolo = partes[4]

            # Verificando os dados antes de realizar o registro.
            if not validar_registro(nome, ip, porta, protocolo):

                resposta = "ERRO|DADOS_INVALIDOS"

                print(f"Registro inválido: {nome}")

            else:

                # Protegendo o acesso ao dicionário.
                with lock:

                    servicos[nome] = {
                        "ip": ip,
                        "porta": porta,
                        "protocolo": protocolo
                    }

                resposta = "OK|SERVICO_REGISTRADO"

                print(f"Serviço registrado: {nome}")

        # 4. Consultando um serviço
        elif operacao == "CONSULTAR" and len(partes) == 2:

            nome = partes[1]

            with lock:
                servico = servicos.get(nome)

            if not nome.strip():

                resposta = "ERRO|DADOS_INVALIDOS"

            elif servico is not None:

                resposta = (
                    f"OK|{servico['ip']}|"
                    f"{servico['porta']}|"
                    f"{servico['protocolo']}"
                )

                print(f"Consulta realizada: {nome}")

            else:

                resposta = "ERRO|SERVICO_NAO_ENCONTRADO"

                print(f"Serviço não encontrado: {nome}")

        else:

            resposta = "ERRO|MENSAGEM_INVALIDA"

        # 5. Enviando a resposta ao cliente
        enviar_mensagem(conexao, resposta)

    except ValueError:

        # Tratando dados inválidos recebidos na mensagem.
        try:
            enviar_mensagem(conexao, "ERRO|DADOS_INVALIDOS")

        except OSError:
            pass

    except OSError as erro:

        print("Erro na comunicação:", erro)

    finally:

        # Encerrando apenas a conexão atendida.
        conexao.close()


# 6. Criando o socket TCP do Name Server
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

servidor.bind((HOST, PORTA))
servidor.listen()

print("Name Server iniciado!")
print(f"Aguardando solicitações em {HOST}:{PORTA}...")

try:

    # 7. Mantendo o Name Server funcionando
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

    print("\nName Server encerrado!")

finally:

    servidor.close()

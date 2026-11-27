
import socket
import threading

# 1. Configurações do Name Server
HOST = "127.0.0.1"
PORTA = 5000

# Dicionário que armazena os serviços registrados.
servicos = {}

# Lock utilizado para controlar o acesso ao dicionário.
lock = threading.Lock()

# Função responsável por atender cada conexão recebida.
# Cada cliente será atendido por uma thread diferente.
def atender_cliente(conexao, endereco):

    try:

        # Evita que uma conexão fique esperando indefinidamente.
        conexao.settimeout(5)

        # 2. Recebendo e separando a mensagem
        mensagem = conexao.recv(1024).decode("utf-8")

        partes = mensagem.split("|")
        operacao = partes[0]

        # 3. Registrando um serviço
        if operacao == "REGISTRAR" and len(partes) == 5:

            nome = partes[1]
            ip = partes[2]
            porta = int(partes[3])
            protocolo = partes[4]

            # Apenas uma thread por vez poderá alterar o dicionário.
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

            # Protegendo também a consulta ao dicionário.
            with lock:
                servico = servicos.get(nome)

            if servico is not None:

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
        conexao.sendall(resposta.encode("utf-8"))

    except ValueError:

        # Tratando informações inválidas recebidas no registro.
        try:
            conexao.sendall("ERRO|DADOS_INVALIDOS".encode("utf-8"))
        except OSError:
            pass

    except OSError as erro:

        print("Erro na comunicação:", erro)

    finally:

        # Encerra apenas a conexão com o cliente.
        # O Name Server continua funcionando.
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

        # Criando uma thread para atender o cliente.
        thread = threading.Thread(
            target=atender_cliente,
            args=(conexao, endereco),
            daemon=True
        )

        # Iniciando a execução da thread.
        thread.start()

except KeyboardInterrupt:

    print("\nName Server encerrado!")

finally:

    servidor.close()

import socket
import threading 

# 1. Configuracoes do Name Server
HOST = "127.0.0.1"
PORTA = 5000

# 2. Dicionario que armazenara os servicos
servicos = {}

# 3. Criando o socket TCP
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

servidor.bind((HOST, PORTA))
servidor.listen()

print("Name Server iniciado!")
print(f"Aguardando solicitacoes em {HOST}:{PORTA}...")

# 4. Mantendo o servidor funcionando = atende várias solicitações uma atras da outra
while True:

    conexao, endereco = servidor.accept()

    mensagem = conexao.recv(1024).decode("utf-8")

    partes = mensagem.split("|")

    operacao = partes[0]

# Se recebermos: REGISTRAR|mensagens|127.0.0.1|5001|TCP
# O split("|") separa a mensagem em partes.
# Posição	Conteúdo
# 0	REGISTRAR
# 1	mensagens
# 2	127.0.0.1
# 3	5001
# 4	TCP

    # 5. Registrar um servico
    if operacao == "REGISTRAR":

        nome = partes[1]
        ip = partes[2]
        porta = int(partes[3])
        protocolo = partes[4]

        servicos[nome] = {
            "ip": ip,
            "porta": porta,
            "protocolo": protocolo
        }

        resposta = "OK|SERVICO_REGISTRADO"

        print(f"Servico registrado: {nome}")

    # 6. Consultar um servico
    elif operacao == "CONSULTAR":

        nome = partes[1]

        if nome in servicos:

            servico = servicos[nome]

            resposta = (
                f"OK|{servico['ip']}|"
                f"{servico['porta']}|"
                f"{servico['protocolo']}"
            )

            print(f"Consulta realizada: {nome}")

        else:

            resposta = "ERRO|SERVICO_NAO_ENCONTRADO"

            print(f"Servico nao encontrado: {nome}")

    else:

        resposta = "ERRO|OPERACAO_INVALIDA"

    # 7. Respondendo ao cliente
    conexao.sendall(resposta.encode("utf-8"))

    conexao.close()

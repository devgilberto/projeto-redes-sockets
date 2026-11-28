
# Tamanho máximo permitido para uma mensagem.
LIMITE_MENSAGEM = 4096


# Função utilizada para enviar mensagens via TCP.
def enviar_mensagem(conexao, mensagem):

    # O \n indica o final da mensagem.
    dados = (mensagem + "\n").encode("utf-8")

    conexao.sendall(dados)


# Função utilizada para receber uma mensagem TCP completa
def receber_mensagem(conexao):

    #Sequencia vazia de bytes
    dados = b""

    # Continua recebendo até encontrar o final da mensagem.
    while b"\n" not in dados:

        parte = conexao.recv(1024)

        # Se não receber mais bytes, a conexão foi encerrada.
        if not parte:
            raise ConnectionError("Mensagem incompleta.")

        #Acumula os bytes recebidos
        dados += parte

        # Evita receber mensagens muito grandes.
        if len(dados) > LIMITE_MENSAGEM:
            raise ValueError("Mensagem muito grande.")

    # Retirando a quebra de linha e convertendo para texto
    mensagem = dados.split(b"\n", 1)[0]

    return mensagem.decode("utf-8")

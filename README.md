# NetCalc — Calculadora Remota TCP/UDP

## Sobre o projeto

Projeto desenvolvido para a disciplina de Redes de Computadores (CIN154)

A NetCalc é uma calculadora remota baseada no modelo cliente-servidor, desenvolvida em Python utilizando sockets TCP e UDP.

A aplicação permite realizar operações matemáticas remotamente, utilizando um servidor de nomes (Name Server) responsável pelo registro e pela localização dos serviços disponíveis.

## Objetivos

- Implementar a comunicação cliente-servidor utilizando TCP e UDP.
- Utilizar um Name Server para registrar e localizar os serviços.
- Permitir o atendimento de múltiplos clientes utilizando threads.
- Comparar o funcionamento e os tempos de resposta dos protocolos.
- Analisar o tráfego gerado pela aplicação utilizando o Wireshark.

## Funcionalidades

- Adição, subtração, multiplicação e divisão.
- Registro automático dos servidores no Name Server.
- Consulta dos serviços pelos clientes antes de cada operação.
- Atendimento concorrente de solicitações.
- Realização de várias operações sem reiniciar os servidores.
- Tratamento de divisão por zero e números inválidos.
- Tratamento de registros inválidos e serviços inexistentes.
- Medição e exibição do tempo de resposta em milissegundos.

## Tecnologias utilizadas

- Python 3
- Socket
- Threading
- Wireshark
- Git e GitHub
- Visual Studio Code

## Arquitetura do projeto

O projeto possui três componentes principais: o Name Server, o servidor TCP e o servidor UDP.

| Componente | Endereço IP | Porta | Protocolo |
|---|---|---|---|
| Name Server | 127.0.0.1 | 5000 | TCP |
| Servidor NetCalc TCP | 127.0.0.1 | 5001 | TCP |
| Servidor NetCalc UDP | 127.0.0.1 | 5002 | UDP |

Os servidores de aplicação registram seus serviços no Name Server durante a inicialização. Quando um cliente deseja realizar uma operação, ele consulta o Name Server para descobrir o endereço e a porta do serviço e, em seguida, comunica-se diretamente com o servidor de aplicação.

Tanto o registro quanto a consulta dos serviços são realizados via TCP. O UDP é utilizado na comunicação direta entre o cliente UDP e seu respectivo servidor.

## Organização dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| name_server.py | Registro e localização dos serviços |
| servidor_tcp.py | Atendimento das operações via TCP |
| servidor_udp.py | Atendimento das operações via UDP |
| cliente_tcp.py | Interface da calculadora TCP |
| cliente_udp.py | Interface da calculadora UDP |
| registro_servico.py | Registro automático dos serviços |
| consulta_servico.py | Consulta dos serviços disponíveis |
| calculadora.py | Processamento das operações matemáticas |
| menu_calculadora.py | Menu e apresentação dos resultados |
| protocolo.py | Envio e recebimento das mensagens TCP |
| teste_name_server.py | Testes de consultas e registros inválidos |
| cliente_servico_inexistente.py | Teste de consulta a um serviço não registrado |

Os arquivos Python estão localizados na pasta `src`.

OBS: Utilizei apenas bibliotecas nativas do Python.

### 1. Iniciar o Name Server

No primeiro terminal:

`python src/name_server.py`

### 2. Iniciar o servidor TCP

No segundo terminal:

`python src/servidor_tcp.py`

### 3. Iniciar o servidor UDP

No terceiro terminal:

`python src/servidor_udp.py`

Mantenha os três servidores funcionando durante os testes.

### 4. Executar o cliente TCP

Em outro terminal:

`python src/cliente_tcp.py`

### 5. Executar o cliente UDP

Em outro terminal:

`python src/cliente_udp.py`

Caso o comando `python` não seja reconhecido no Windows, utilizar `py` ou o caminho do executável Python instalado no computador (que é o meu caso).

## Utilizando a calculadora

Ao executar um dos clientes, será apresentado um MENU com as seguintes opções:

- 1 — Adição
- 2 — Subtração
- 3 — Multiplicação
- 4 — Divisão
- 0 — Sair

Após selecionar uma operação, informar os dois números desejados.

O cliente consultará o Name Server, enviará a solicitação ao servidor de aplicação e vai ser exibido o resultado, junto ao tempo de resposta.

## Testes adicionais

Testar a consulta de um serviço inexistente:

`python src/cliente_servico_inexistente.py`

Ou testar as consultas e validação dos registros no Name Server:

`python src/teste_name_server.py`

## Protocolo de comunicação

A comunicação utiliza mensagens de texto codificadas em UTF-8, com campos separados pelo caractere `|`.

Exemplos de mensagens:

- Registro: `REGISTRAR|calculadora_tcp|127.0.0.1|5001|TCP`
- Consulta: `CONSULTAR|calculadora_tcp`
- Operação: `CALC|+|10.0|5.0`
- Resposta: `OK|15.0`
- Erro: `ERRO|DIVISAO_POR_ZERO`

Nas comunicações TCP, as mensagens são finalizadas com uma quebra de linha (`\n`), permitindo identificar o final de cada mensagem.

## Resultados

Durante os testes, foi realizada a mesma operação matemática utilizando os dois protocolos.

| Protocolo | Pacotes na comunicação direta | Tempo de resposta |
|---|---:|---:|
| TCP | 11 | 5,5744 ms |
| UDP | 2 | 32,4512 ms |

O UDP apresentou uma quantidade menor de pacotes por não precisar estabelecer ou encerrar uma conexão. Entretanto, nessa medição, o TCP apresentou um tempo de resposta menor.

Um dos motivos disso acontecer é porque a comparação não contempla todos os custos do TCP. O 3-way-handshake não foi incluido na medição. 

Em outros testes que fiz após esse, o tempo de resposta variou bastante. Em alguns momentos, o TCP era mais rápido, em outros, o UDP obteve um tempo maior (como foi o caso desse).

+ Os testes foram realizados localmente, utilizando o endereço de loopback. Os tempos podem variar de acordo com as condições de execução.

## Análise no Wireshark

O tráfego da aplicação foi analisado utilizando o Wireshark, observando os registros dos serviços, as consultas ao Name Server e as comunicações diretas via TCP e UDP.

Filtro utilizado:

`tcp.port == 5000 || tcp.port == 5001 || udp.port == 5002`

As capturas estão localizadas na pasta `capturas_wireshark`.
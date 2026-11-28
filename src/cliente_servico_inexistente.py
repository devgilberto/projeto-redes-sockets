
from consulta_servico import consultar_servico

# Nome de um serviço que não foi registrado.
nome = "pagamentos"

print("================================")
print("   TESTE DE SERVIÇO INEXISTENTE")
print("================================")

print(f"\nConsultando o serviço: {nome}")

# Consultando o Name Server.
servico = consultar_servico(nome)

# Caso o serviço não exista ou a consulta falhe,
# o cliente não tenta iniciar outra comunicação.
if servico is None:

    print("\nNenhum serviço localizado.")
    print("Não foi possível iniciar a comunicação.")
    print("Cliente encerrado.")


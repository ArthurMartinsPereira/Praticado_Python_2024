# Mais um exemplo do uso de um 'dict', dessa vez com mais itens sendo associados a uma 'chave'.

# Aqui é criada uma lista [] e dentro dela estão os dicionários {}.
# Aqui as chaves receberam nomes especificos: nome, casa, patrono. Isso torna mais fácil de se buscar as informações.
alunos = [
    {"nome": "Hermione", "casa": "Grifinória", "patrono": "Lontra"},
    {"nome": "Harry", "casa": "Grifinória", "patrono": "Cervo"},
    {"nome": "Ron", "casa": "Grifinória", "patrono": "Cachorro"},
    {"nome": "Draco", "casa": "Soncerina", "patrono": None}
]
# Nesse loop buscamos através das chaves os dados armazenados:
for aluno in alunos:
    print(aluno["nome"], aluno["casa"], aluno["patrono"], sep=", ")

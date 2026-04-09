# Nessa aula eu comecei  aprender sobre como as bibliotecas de códigos funcionam no python:
# As bibliotecas servem para compartilhar trechos de código entre os seus próprios projetos ou os de outras pessoas...
# Elas fazem isso através dos Módulos, els são blibliotecas que possuem uma ou mais funções e outras recursos...
# Seu propósito principal é a reutilização de códigos, especialmente se você utiliza muito as mesmas ...
# funções em seus códigos, assim descartando a necessidade de copiar e colar esses trechos diretamente.

# O python já vem com algumas dessas bibliotecas instaladas nele, porém elas não são acessiveis por padrão.
# Para acessa-las é necessário utilizar a palavra chave 'import'.

# EX Moéda:

# import random                                # Essa é a biblioteca random.
# moeda = random.choice(["cara", "coroa"])     # Aqui nós usamos a função choice para realizar um jogo de cara ou coroa.
# print(moeda)

# Uma alternativa diferente:
from random import choice   # É possivel especificar qual função você quer importar em vez de trazer tudo.
moeda = choice(["cara", "coroa"])
print(moeda)

# O primeiro método é util caso você deseje sempre associar as funções de random a essa biblioteca.
# A segunda é util no caso de você só querer utilizar algumas das funções da biblioteca em vez de todas.

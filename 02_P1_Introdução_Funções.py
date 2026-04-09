# Criando Calculadora Simples
# É possivel colocar funções dentro de outras funções.
# Em alguns caso pode ser necessário mudar o tipo da variável, pois ela geralmente vem como string.
# Alguns Tipos: str, int, float, boolean.

n1 = float(input("Primeiro Número: "))
n2 = float(input("Segundo Número: "))

print(n1 + n2)

# Arredondando:
n3 = round(n1 + n2)
# O ':,' dentro das {} serve para pontuar altomaticamente o número se necessário, Ex: em vez de 1000 será 1,000.
print(f"{n3:,}")
# Outro exemplo.
n4 = round(n1 / n2, 2)
print(n4)
# O 2 é um valor dado a um parametro da função 'round', aqui ele aredonda o até o segundo número depois da virgula
# Outra opção seria além da função round utilizando a 'F string' assim print(f"{n4:.2f}")





# (Anotação: parametros existem dentro de funções, eles podem ser vistos na documentação do python se necessário).
# (Alguns parametros podem receber diferentes valores caso você deseje mudar o funcionamento padrão deles).
# (Anotação:O Python possuí um 'modo interativo' que permite a execução imediata de comandos, através do Python Console)

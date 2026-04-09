# Progamando uma calculadora simples:
n1 = float(input("Primeiro número: "))
n2 = float(input("Segundo número: "))

print("Escolha 1 para Somar")
print("Escolha 2 para Subtrair")
print("Escolha 3 para Dividir")
print("Escolha 4 para Multiplicar")

op = int(input("Escolha uma opção: "))
# Precisei mudar os valores da variável 'op' para 'int' pois a função input os salva como str.
# Então o if e else não os lia como números mas como strings.

if op == 1:
    print(f"A soma é igual à {n1 + n2}")
elif op == 2:
    print(f"A subtração é igual à {n1 - n2}")
elif op == 3:
    print(f"A divisão é igual à {n1 / n2}")
elif op == 4:
    print(f"A multiplicação é igual à {n1 * n2}")
else:
    print(f"{op} Não é uma das opções!!")

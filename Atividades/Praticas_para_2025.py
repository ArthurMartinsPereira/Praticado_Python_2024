# 1) Atividade Gerenciador de Estoque:

estoque = [
    {"nome": "caneta", "quantidade": 50},
    {"nome": "lápis", "quantidade": 40},
]


def main():
    print(" ==Gerenciador de Estoque== ")
    print(" 1) Adicionar produto no estoque: ")
    print(" 2) Remover produto do estoque: ")
    print(" 3) Atualizar quantidade de um produto: ")
    print(" 4) Listar todos os produtos: ")
    print(" 5) Sair: ")
    op = int(input(" Escolha uma das opções: "))

    while True:
        if op == 1:
            add_prouto(estoque)
            break
        elif op == 2:
            print("")
            break
        elif op == 3:
            print("")
            break
        elif op == 4:
            list_produc(estoque)
            break
        elif op == 5:
            break
        else:
            print("essa não é uma opção!!")
            op = int(input(" Escolha uma das opções: "))


# Adicionar
def add_prouto(est):
    prod = input("Informe o Produto: ")
    quant = int(input("Informe a Quantidade: "))
    for item in est:
        if item["nome"].lower() == prod.lower():
            print(f"Esse item já está no Estoque!")
            return
    est.append({"nome": prod, "quantidade": quant})
    print(f"Produto adicionado com sucesso!")


# Remover
# def del_prouto(est):

# Atualizar
def atualizar_quant(est):
    nome = input("Qual produto será atualizado?").lower()
    quantnew = int(input("Informe a nova quantidade: "))
    for item in est:
        if item["nome"].lower() == nome:
            item["quantidade"] = quantnew
            print(f"Quantidade de {nome} atualizada para {quantnew}!")
            return

    print("Esse item não está no estoque!")


# Listar produtos
def list_produc(est):
    for iten in est:
        print("Produto: ", iten["nome"], "|  Quatidade: ", iten["quantidade"])


main()

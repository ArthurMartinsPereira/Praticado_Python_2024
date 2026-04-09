import random


def main():
    print("Scale Quest: \n")
    nome = input("Por favor me diga seu nome: ")
    print(f"{nome}, é um aventureiro que está tentando retornar para casa depois de uma longa expedição...")
    hp, st, sp, lv = status_player()
    print(f"Seus status: "
          f"HP = {hp}/ "
          f"Força = {st}/ "
          f"Velocidade = {sp}/ "
          f"Nível = {lv} \n")

    print(f"muito bem {nome}, para chegar em casa você deve escolher entre dois caminhos...")
    print("O primeiro é ir pelo caminho da montanha, tem menos mostros, mas o caminho é ingreme...")
    print("O segundo é pelo caminho da caverna, que tem mais monstros, mas é uma rota estável...")
    print("(1) montanha // (2) caverna ")
    escolha = valor_correto("Escolha seu caminho com sabedoria: ")
    em1 = 0
    ec1 = 0

    while escolha != 1 and escolha != 2:
        print("Essa não é uma opção!!!")
        escolha = valor_correto("Escolha seu caminho com sabedoria: ")

    # Escolhendo o caminho inicial:
    if escolha == 1:
        print("Você escolheu a rota da montanha!")
        em1 = montanha()
    elif escolha == 2:
        print("Você escolheu a rota da caverna!")
        ec1 = caverna()

    # Escolhas dos Caminhos:
    # Montanha:
    if em1 == 1:
        print("Você tenta desviar da rocha.")
    elif em1 == 2:
        print("Você tenta bloquear a rocha.")
    # Caverna
    if ec1 == 1:
        print("Você tenta atacar o morcego gigante.")
    elif ec1 == 2:
        print("Você tenta distrair o morcego jogando sua tocha.")


# Rota da Montanha parte 1:
def montanha():
    em1 = 0
    print("Você começa a escalar a montanha...")
    print("Após alguns minutos Você escuta um som alto...")
    print("Ao olhar para cima você ve uma rocha caindo em sua direção...")
    print("Oque você faz: 1 tenta desviar da rocha // 2 tenta bloquear a rocha com seu escudo.")
    while em1 != 1 and em1 != 2:
        em1 = valor_correto("Escolha com sabedoria: ")
        if em1 != 1 and em1 != 2:
            print("Essa não é uma opção!!!")
    return em1


# Rota da Caverna parte 1:
def caverna():
    ec1 = 0
    print("Você adentra a caverna usando sua tocha para iluminar o cominho...")
    print("Algum tempo se passa, quando derrepente você sente um impacto na suas costas...")
    print("Após se recompor você saca sua espada e encara seu inimigo, um morcego gigante...")
    print("Oque você faz: 1 tenta ataca-lo diretamente // 2 tenta distrai-lo jogando sua tocha.")
    while ec1 != 1 and ec1 != 2:
        ec1 = valor_correto("Escolha com sabedoria: ")
        if ec1 != 1 and ec1 != 2:
            print("Essa não é uma opção!!!")
    return ec1


def valor_correto(mssg, tipo_valido=int):
    while True:
        try:
            valor = tipo_valido(input(mssg))
            return valor
        except ValueError:
            print("Essa não é uma opção válida! Escreva um 1 ou 2! ")


def status_player():  # Anotação: não é preciso criar 'argumentos' caso você já tenha valores na def.
    hp = random.randint(14, 25)
    st = random.randint(4, 10)
    sp = random.randint(5, 10)
    lv = 1
    return hp, st, sp, lv


main()

# Importação e estilo
from random import randint
from time import sleep

negrito = "\033[1m"
normal = "\033[0m"

# Escolha do jogador e do computador e interface
pc = randint(1, 3)
print("Suas opções: \n [ 1 ] PEDRA\n [ 2 ] PAPEL\n [ 3 ] TESOURA")
escolha: str = input("Qual é a sua jogada: ").strip()
if escolha not in ("1", "2", "3"):
    print("Escolha inválida, digite uma das opções acima!")
else:
    print("JO")
    sleep(0.5)
    print("KEN")
    sleep(0.5)
    print("PO!!!")
    sleep(0.5)
    print(20 * f"{negrito}-=-{normal}")

    # Associando as opções aos números
    if escolha == "1":
        jogadaJ = "pedra"
    elif escolha == "2":
        jogadaJ = "papel"
    else:
        jogadaJ = "tesoura"

    if pc == 1:
        jogada = "pedra"
    elif pc == 2:
        jogada = "papel"
    else:
        jogada = "tesoura"

    # Condições e jogada
    print(f"Computador jogou {jogada}\nJogador jogou {jogadaJ}")
    print(20 * f"{negrito}-=-{normal}")

    if jogadaJ == jogada:
        print("EMPATE!!!")
    elif (
        (jogadaJ == "pedra" and jogada == "tesoura")
        or (jogadaJ == "papel" and jogada == "pedra")
        or (jogadaJ == "tesoura" and jogada == "papel")
    ):
        print("JOGADOR VENCE!!!")
    else:
        print("COMPUTADOR VENCE!!!")


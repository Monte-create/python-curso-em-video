# Cores
vermelho = "\033[31m"
amarelo  = "\033[33m"
normal = "\033[m"


tot = 0
numero = int(input("Digite um número: "))
for c in range(1, numero + 1):
    if numero % c == 0:
        print(vermelho, end = "")
        tot += 1
    else:
        print(amarelo, end = "")
    print(f"{c} ", end=" ")

print(f'\n{normal}O número {numero} foi divisivel {tot} vezes')

if tot == 2:
    print('Esse número É PRIMO!!')
else:
    print('Esse número NÃO É PRIMO!!')
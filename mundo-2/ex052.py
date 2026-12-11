eh_primo = True
numero = int(input("Digite um número inteiro: "))
if numero <= 1:
    print("Esse número não é primo!")
else:
    for c in range(2, numero):
        if numero % c == 0:
            eh_primo = False

    if eh_primo == True:
        print('Esse número É PRIMO!!')
    else:
        print('Esse número NÃO É PRIMO!!')


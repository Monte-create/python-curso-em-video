from datetime import date

cont2 = 0
cont = 0
for c in range(1,8):
    nascimento = int(input(f'Em que ano a {c}ª pessoa nasceu? '))

    idade = date.today().year - nascimento 
    if idade >= 18:
        cont += 1
    else:
        cont2 += 1

print(f'Ao todo tivemos {cont} pessoas maiores de idade\n e também tivemos {cont2} pessoas menores de idade')

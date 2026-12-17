n1 = int(input('Primeiro valor: '))
n2 = int(input('Segundo valor: '))
e = ''

while e != '5':
    print('[ 1 ] Somar\n[ 2 ] Multiplicar\n[ 3 ] Maior\n[ 4 ] Novos números\n[ 5 ] Sair do programa')
    e = input('>>>> Qual é sua opção? ')

    if e == '1':
        print(f'A soma entre {n1} e {n2} é {n1 + n2}')
    if e == '2':
        print(f'O produto entre {n1} e {n2} é {n1 * n2}')

    if e == '3' and n1 > n2:
        print(f'Entre {n1} e {n2}, {n1} é o maior número')
    elif e == '3' and n2 > n1:
        print(f'Entre {n1} e {n2}, {n2} é o maior número')
    elif e == '3' and n1 == n2:
        print(f'{n1} e {n2} são iguais')

    if e == '4':
        n1 = int(input('Primeiro valor: '))
        n2 = int(input('Segundo valor: '))

    if e == '5':
        print('FIM!')

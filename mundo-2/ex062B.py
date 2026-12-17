print('SUPER GERADOR DE P.A')
print(30 * '=')
a1 = int(input('Primeiro termo: '))
r = int(input('Razão: '))
termo = a1
c = 1
total = 0
opc = 10

while opc > 0:
    total = total + opc
    while c <= total:
        print(termo, end = ' ➜ ')
        c = c + 1
        termo = termo + r
    print('PAUSA')
    opc = int(input('Quantos termos você quer ver a mais? '))
print(f'Programa finalizado, foram mostrados {total} termos')
    
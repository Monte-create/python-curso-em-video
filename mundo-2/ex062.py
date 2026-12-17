print('SUPER GERADOR DE P.A')
print(30 * '=')
a1 = int(input('Primeiro termo: '))
r = int(input('Razão: '))
escolha = 1
termo = a1
c = 1
while c <= 10:
    print(termo, end = ' ➜ ')
    c = c + 1
    termo = termo + r
print('PAUSA')

total = 10 
while escolha > 0:
    escolha = int(input('Quantos termos você quer mostrar a mais: '))
    c = 1
    total = total + escolha
    while c <= escolha :
        print(termo, end =' ➜ ')
        c = c + 1
        termo = termo + r
    if escolha != 0:
        print('PAUSA')

print(f'Programa finalizado, foram mostrados {total} termos')

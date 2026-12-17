print('GERADOR DE P.A')
print(30 * '=')

a1 = int(input("Informe o primeiro termo: "))
r = int(input("Informe a razão: "))
termo = a1
c = 1
while c <= 10:
    print(termo, end = ' ➜ ')
    c = c + 1
    termo = termo + r
print('FIM')

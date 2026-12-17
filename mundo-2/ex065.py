n = float(input('Digite um número: '))
r = input('Quer continuar? [S/N] ').strip().upper()
c = 1
soma = n
maior = menor = n
while r == 'S':
    n = float(input('Digite um número: '))
    r = input('Quer continuar? [S/N] ').strip().upper()
    c += 1
    soma += n
    if n > maior:
        maior = n 
    if n < menor:
        menor = n
media = soma / c
print(f'Você digitou {c} números e a média dos números digitados é {media :.2f}')
print(f'O maior valor foi {maior :.2f} e o menor valor foi {menor :.2f}')


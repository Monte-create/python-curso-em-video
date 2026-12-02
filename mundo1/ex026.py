frase = input('Digite uma frase: ').strip().lower()
qntd = frase.count('a')
ap1 = frase.find('a')

print('A letra A aparece {} vezes na frase.'.format(qntd))
print('A primeira letra A apareceu na posição {}'.format(ap1 + 1))
#print('A última letra A apareceu na posição {}'.format())

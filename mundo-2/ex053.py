import unicodedata

sem_acento = ''
frase = input('Digite uma frase: ').lower().strip().replace(' ','')
identificação = unicodedata.normalize('NFD',frase)

for c in identificação:
    juntar = unicodedata.combining(c)
    if juntar == 0:
        sem_acento += c


print(f'O inverso de {sem_acento} é {sem_acento[::-1]}')

if sem_acento == sem_acento[::-1]:
    print('A frase digitada é um palíndromo')
else:
    print('A frase digitada não é um palíndromo')

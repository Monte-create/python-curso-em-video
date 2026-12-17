from random import randint

pc = randint(0,10)
chute = int(input('Escolha um número inteiro de 0 a 10: '))
while chute != pc:
    chute = int(input('Tente novamente: '))
print('PARABÉNS, VOCÊ ACERTOU!!')
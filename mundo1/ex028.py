from random import randint
from time import sleep
print('-=-' * 30)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=-' * 30)
n = randint(0,5) #faz o computador pensar
tentativa = int(input('Em que número eu pensei? ')) #jogador tenta adivinhar
print('PROCESSANDO...')
sleep(2)
if tentativa == n: #se ganhar
    print('PARABÉNS! Você conseguiu me vencer!')
else: #se perder
    print('GANHEI! Eu pensei no número {} e não no {}!'.format(n,tentativa))


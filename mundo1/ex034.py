salário = float(input('Qual é o salário do funcionário? R$'))
if salário > 1250.00:
    aumentado = 1.1 * salário
else:
    aumentado = 1.15 * salário
print('Quem ganhava R${:.2f} passa a ganhar R${:.2f} agora.'.format(salário,aumentado))


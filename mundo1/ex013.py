salário = float(input('Qual é o salário do funcionário? R$'))
desconto15 = salário * 1.15
print('Um funcionário que ganhava R${:.2f}, com 15% de aumento, passa a receber R${:.2f}.'.format(salário,desconto15))
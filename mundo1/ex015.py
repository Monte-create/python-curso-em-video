dias = int(input('Quantos dias alugados? '))
quilometros = float(input('Quantos Km rodados? '))
aluguel = (60 * dias) + (0.15 * quilometros)
print('O total a pagar é de R${:.2f}'.format(aluguel))

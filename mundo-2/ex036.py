# Juntando informações
casa = float(input('Valor da casa: R$'))
salario = float(input('Salário do comprador: R$'))
tempo = int(input('Quantos anos de financiamento? '))
prestacao = casa / (12 * tempo)

# Mensagem dos valores
print('Para pagar uma casa de R${:.2f} em {} anos a prestação será de R${:.2f}'.format(casa,tempo,prestacao))

# Condições
if prestacao <= 0.3 * salario:
    print('Empréstimo APROVADO!')
else:
    print('Empréstimo NEGADO!')


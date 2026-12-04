distância = float(input('Qual é a distância da sua viagem? '))
opc1 = 0.50 * distância
opc2 = 0.45 * distância
print('Você está prestes de começar uma viagem de {:.2f} Km'.format(distância))
if distância <= 200:
    print('E o preço da sua passagem será de {:.2f}R$'.format(opc1))
else:
    print('E o preço da sua passagem será de {:.2f}R$'.format(opc2))

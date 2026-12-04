v = float(input('Qual a velocidade atual do carro? '))
multa = 7 * (v - 80)
if v > 80:
    print('MULTADO! Você excedeu o limite permitido que é de 80 Km/h')
    print('Você deve pagar uma multa de R${:.2f}'.format(multa))
print('Tenha um bom dia! Dirija com segurança!')

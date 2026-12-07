# Dados e cálculo do IMC
peso: int = int(input('Informe seu peso (Kg): '))
altura: float = float(input('Informe sua altura (m): '))
IMC = peso / (altura ** 2 )
print('O IMC dessa pessoa é {:.1f}'.format(IMC))

# Condições
if IMC < 18.5:
    print('Você está ABAIXO DO PESO NORMAL')
elif IMC >= 18.5 and IMC < 25:
    print('Parabéns! Você está NO PESO IDEAL')
elif IMC >= 25 and IMC < 30:
    print('Você está na faixa de SOBREPESO')
elif IMC >= 30 and IMC < 40:
    print('Você está na faixa de OBESIDADE')
else:
    print('Você está na faixa de OBESIDADE MÓRBIDA')
    
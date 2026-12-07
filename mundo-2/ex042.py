# Dados
r1: float = float(input('Primeiro segmento: '))
r2: float = float(input('Segundo segmento: '))
r3: float = float(input('Terceiro segmento: '))

if r1 < r2 + r3 and r1 > abs(r2 - r3): 
    print('Os segmentos acima PODEM FORMAR um triângulo', end = ' ' )
    if r1 == r2 == r3 :
        print('EQUILÁTERO!')
    elif r1 != r2 and r1 != r3 and r2 != r3:
        print('ESCALENO!')
    else:
        print('ISÓCELES!')
else:
    print('Os segmentos acima NÃO PODEM FORMAR um triângulo')


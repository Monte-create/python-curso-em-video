print('-=-' * 20)
print('Analisador de triângulos')
print('-=-' * 20)
r1 = float(input('Primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento '))
if r2 + r3 > r1 > abs(r2 - r3):
    print('Essas retas PODEM FORMAR um triângulo.')
else:
    print('Essas retas NÃO PODEM FORMAR um triângulo.')

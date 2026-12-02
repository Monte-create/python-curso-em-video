from math import radians,cos,sin,tan
ang = float(input('Digite o ângulo que vc deseja: '))
rad = radians(ang)
print('O ângulo de {} tem o SENO de {:.2f}'.format(ang,sin(rad)))
print('O ângulo de {} tem o COSSENO de {:.2f}'.format(ang,cos(rad)))
print('O ângulo de {} tem a TANGENTE de {:.2f}'.format(ang,tan(rad)))


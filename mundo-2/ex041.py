# Importações
from datetime import date

# Dados e Cálculo da idade
atual = date.today().year
anoN: int = int(input('Ano de nascimento: '))
idade = atual - anoN
print('O atleta tem {} anos'.format(idade))

# Condições e resultado
if idade <= 9:
    print('Classificação: MIRIM')
elif idade <= 14:
    print('Classificação: INFANTIL')
elif idade <= 19:
    print('Classificação: JUNIOR')
elif idade <= 25:
    print('Classificação: SÊNIOR')
else:
    print('Classificação: MASTER')


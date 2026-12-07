# Importações
from datetime import date

# Dados e cálculo da idade
anoN: int = int(input('Ano de nascimento: '))
atual = date.today().year
idade = atual - anoN
print('Quem nasceu em {} tem {} anos de idade em {}'.format(anoN,idade,atual))
saldo = (anoN + 18) - atual
ano18 = anoN + 18

# Condições
if idade < 18:
    print('Ainda faltam {} anos para o alistamento.'.format(saldo))
    print('Seu alistamento será em {}.'.format(ano18))
elif idade > 18:
    print('Você ja deveria ter se alistado há {} anos'.format(atual - ano18))
    print('Seu alistamento foi em {}'.format(ano18))
else:
    print('Você deve se alistar IMEDIATAMENTE!')




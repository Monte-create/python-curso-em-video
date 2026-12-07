# Notas e cálculo da média aritmética
n1: float = float(input('Primeira nota: '))
n2: float = float(input('Segunda nota: '))
media = (n1 + n2) / 2
print('Tirando {:.1f} e {:.1f}, a média do aluno é {:.1f}'.format(n1,n2,media))

# Condições e resultado
if media < 5.00:
    print('O aluno está REPROVADO!')
elif media >= 5 and media <= 6.9 :
    print('O aluno está de RECUPERAÇÃO!')
else:
    print('O aluno foi APROVADO!')


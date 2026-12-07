# Escolhas
n: int = int(input('Digite um número inteiro: '))
print('Escolha uma dessas bases para conversão: ')
print('[ 1 ] converter para BINÁRIO')
print('[ 2 ] converter para OCTAL')
print('[ 3 ] converter para HEXADECIMAL')
escolha: int = int(input('Sua opção: '))

# Conversões
bin = format(n,'b')
oct = format(n,'o')
hex = format(n,'X')

#Condições e resultado
if escolha == 1:
    print('{} convertido para BINÁRIO é igual a {}'.format(n,bin))
elif escolha == 2: 
    print('{} convertido para OCTAL é igual a {}'.format(n,oct))
elif escolha == 3:
    print('{} convertido para HEXADECIMAL é igual a {}'.format(n,hex))
else:
    print('Opção inválida!')

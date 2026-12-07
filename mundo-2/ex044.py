# "Interface"
compra: float = float(input('Preço das compras: R$'))
print('[ 1 ] À vista dinheiro/cheque ')
print('[ 2 ] À vista no cartão ')
print('[ 3 ] Em até 2x no cartão')
print('[ 4 ] 3x ou mais no cartão ')
metodo: int = int(input('Escolha o método de pagamento: '))

# Métodos aplicados e parcela com desconto
vistadc = 0.9 * compra
vistac = 0.95 * compra
cartão1 = compra
cartão2 = 1.2 * compra

# Condições e resultado da escolha do método
print('O valor padrão é {:.2f}R$'.format(compra))
if metodo == 1:
    print('Pagando a vista no dinheiro ou cheque o preço fica {}R$'.format(vistadc))
elif metodo == 2:
    print('Pagando a vista no cartão o preço fica {}R$'.format(vistac))
elif metodo == 3:
    print(' pagando em até 2x no cartão o preço fica {}R$'.format(cartão1))
elif metodo == 4:
    np: int = int(input('Quantas parcelas? '))
    parcela = cartão2 / np
    print('Pagando em até {}x no cartão a parcela fica {:.2f} R$/mês e o preço com juros fica {:.2f}R$'.format(np,parcela,cartão2))
else:
    print('Por favor, digite um metodo de pagamento válido')

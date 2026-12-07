nome = input('Digite seu nome completo: ').strip()
dividido = nome.split()
contagem = nome.replace(' ','')
print('Analisando seu nome...')
print(f'Seu nome em maiúsculas é {nome.upper}')
print(f'Seu nome em minúsculas é {nome.lower}')
print(f'Seu nome tem ao todo {len(contagem)} letras')
print(f'Seu primeiro nome é {dividido[0]} e ele tem {len(dividido[0])} letras')


sexo = input('Informe seu sexo: [M/F] ').strip().upper()[:1]
while sexo not in ('M','F'):
    sexo = input('Opção inválida. Informe seu sexo: [M/F] ').strip().upper()[:1]
print(f'Sexo {sexo} registrado com sucesso!')
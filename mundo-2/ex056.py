soma_idades = 0
contM = 0
idadeM_velho = 0
nome_velho = ""
contF = 0
for c in range(1, 5):
    print(f"----- {c}ª PESSOA -----")
    nome = input("Nome: ")
    idade = int(input("Idade: "))
    sexo = input("Sexo [M/F]: ").upper().strip()
    soma_idades += idade
    if sexo == "M":
        contM += 1
    if sexo == 'M' and (contM == 1 or idade > idadeM_velho ):
        idadeM_velho = idade
        nome_velho = nome
    if sexo == "F" and idade < 20:
        contF += 1

média = soma_idades / 4

if contF != 1:
    texto = "mulheres"
else:
    texto = "mulher"


print(f"A média de idade do grupo é de {média} anos")
if contM > 0:
    print(f"O homem mais velho tem {idadeM_velho} anos e se chama {nome_velho}")
print(f"Ao todo temos {contF} {texto} com menos de 20 anos")

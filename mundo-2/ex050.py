soma = 0
contador = 0
for c in range(1, 7):
    n = int(input(f"Digite o {c}º número inteiro: "))
    if n % 2 == 0:
        contador += 1
        soma += n


if contador == 1:
    texto = "número par"
else:
    texto = "números pares"
print(f"Você informou {contador} {texto} e a soma foi {soma}")

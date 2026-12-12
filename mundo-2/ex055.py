ref = float(input("Peso da 1ª pessoa: "))
maior = menor = ref

for c in range(2, 6):
    peso = float(input(f"Peso da {c}ª pessoa: "))
    if peso > maior:
        maior = peso

    if peso < menor:
        menor = peso

print(f"O maior peso é {maior} e o menor peso é {menor}")

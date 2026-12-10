a1 = int(input("Digite o primeiro termo: "))
razão = int(input("Digite a razão: "))
ultimo = a1 + (9 * razão)

for c in range(a1, ultimo + razão, razão):
    print(c, end=" → ")
print("ACABOU")

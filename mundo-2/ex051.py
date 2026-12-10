# Interface e definições
print(30 * "=")
print("10 TERMOS DE UMA P.A")
print(30 * "=")

# Reunindo dados
a1 = int(input("Primeiro termo: "))
r = int(input("Razão: "))

# Laço e cálculo dos outros termos
for c in range(1, 11):
    termo = a1 + ((c - 1) * r)
    print(termo, end = " → ")
print('ACABOU')
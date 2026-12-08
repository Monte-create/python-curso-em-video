cont = 0
s = 0
for c in range(0,500,3):
    if c % 2 != 0:
        cont = cont + 1
        s = s + c
print(f'A soma de todos os {cont} valores é {s}', end = ' ')

n = 0
c = 0
total = 0
n = int(input("Digite um número [999 para parar]: "))
while n != 999:
    c = c + 1
    total = total + n
    n = int(input("Digite um número [999 para parar]: "))
print(f"Foram digitados {c} números e a soma entre os {c} números é {total}!")


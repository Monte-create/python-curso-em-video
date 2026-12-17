print(30 * '-')
print('SEQUÊNCIA DE FIBONACCI')
print(30 * '-')
nt = int(input('Quantos termos você quer mostrar? '))
c = 1 
A = 0
B = 1
while c <= nt:
    print(A, end = ' ➜ ')
    C = A
    A = B
    B = C + B   
    c = c + 1
print('FIM!')

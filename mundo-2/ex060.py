from math import factorial

n = int(input('Digite um número para calcular seu fatorial: '))
fatorial = factorial(n)
c = n

print(f'{n}! = ' , end = '' )

while c >=1 :
    if c > 1 :
        print(c, end = ' x ' )
    else:
        print(c, end = '' ) 
    c = c -1

        
print(f' = {fatorial}')        

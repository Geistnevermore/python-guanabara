# calculo de fatorial

from math import factorial

n = int(input('Digite um número para calcular seu Fatorial: '))
f = factorial(n)

print('O fatorial de {} é {}'.format(n, f))


#forma tradicional

#n = int(input('Digite um número para calcular seu fatorial: '))
#c = n
#f = 1

#while c > 0:
#   print('{}'.format(c), end= '')
#   print('x' if c > 1 else '=', end='' )
#   f *= c
#   c -= 1
# print ('O fatorial de {} é {}'.format(n, f))
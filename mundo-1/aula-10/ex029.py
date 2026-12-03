# maior é menor número

num1 = float(input('Digite um número '))
num2 = float(input('Digite um número '))
num3 = float(input('Digite um número '))

maior = num1
if num2 > maior:
    maior = num2
if num3 > maior:
    maior = num3

menor = num1
if num2 < menor:
    menor = num2
if num3 < menor:
    menor = num3

print('O maior número é {}'.format(maior))
print('O manor número é {}'.format(menor))
# analisando triângulo v.1.0

lado1 = float(input('Digite o valor de um dos lados '))
lado2 = float(input('Digite o valor de um dos lados '))
lado3 = float(input('Digite o valor de um dos lados '))

if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):
    print('Forma um triângulo')
else:
    print('Não forma um triângulo')
# aumentos múltiplos

salario_base = float(input('Digite o salário do funcionário '))

if salario_base > 1.200:
    aumento1 = (salario_base * 0.10) + salario_base
    print('O seu novo salário é R${:.2f}'.format(aumento1))
else:
    aumento2 = (salario_base * 0.15) + salario_base
    print('Seu novo salário é de R${:.2f}'.format(aumento2))
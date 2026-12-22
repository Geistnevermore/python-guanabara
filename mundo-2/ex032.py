# Aprovação de um empréstimo

valor_casa = float(input('Digite o valor do imóvel R$'))
salario = float(input('Digite o quanto você recebe R$'))
anos = float(input('Em quantos anos você pretende pagar '))

parcela = valor_casa / (anos * 12)

if parcela > (salario * 0.30):
    print(f'O valor da sua parcela será {parcela}')
    print('Você não pode fazer um empréstimo, as parcelas correspodem acima de 30 porcento do seu salário')
else:    
    print('{}'.format('Empréstimo aprovado '))

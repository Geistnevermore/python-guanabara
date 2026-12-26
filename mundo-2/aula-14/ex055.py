# Criando menu

valor1 = int(input('Digite o primeiro valor: '))
valor2 = int(input('Digite o segundo valor: '))
escolha = ''

while escolha != '5':
    print('''
[1] somar
[2] multiplicar
[3] maior
[4] novos números
[5] sair do programa
''')
    escolha = input('Qual sua opção...').strip()

    if escolha == '1':
        print(f'A soma entre {valor1} e {valor2}, é igual a {valor1 + valor2}')
    elif escolha == '2':
        print(f'A multiplicação entre {valor1} e {valor2}, é igual a {valor1 * valor2}')
    elif escolha == '3':
        if valor1 > valor2:
            print(f'{valor1} é maior que {valor2}')
        else: 
            print(f'{valor2} é maior que {valor1}')
    elif escolha == '4':
        valor1 = int(input('Digite o primeiro valor: '))
        valor2 = int(input('Digite o) segundo valor: '))
    elif escolha == '5':
        print('Terminando...')
    else:
        print('opção inválida...')
print('Acabou')
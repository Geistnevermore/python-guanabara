#pessoa = ''
#nome = ''

#while pessoa != 'F' and pessoa != 'M':
#    nome = input('Digite seu nome: ')
#    pessoa = input('Digite seu sexo [F/M]: ').strip().upper()
#    if pessoa == 'F':
#        print(f'Prazer rm conhece-lâ {nome}')
#    else:
#        print(f'Prazer em conhecê-lo {nome}')

#ou

sexo = str(input('informe seu sexo: [M/F]').strip().upper()[0])

while sexo not in 'MmFf':
    sexo = str(input('Dados inválidos. Por favor, informe seu sexo: ').strip().upper()[0])
print('Sexo {} registrado com sucesso'.format(sexo))
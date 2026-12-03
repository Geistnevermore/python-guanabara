# indicar o primeiro e últim nome de alguém

nome = str(input('Digite seu nome completo '))

separar = nome.split()

print('Seu primeiro nome é {}. E seu último nome é {}.'.format(separar[0], separar[-1]))

# -1 pega o último item de uma lista
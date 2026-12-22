# conversor de bases númericas

num = int(input('Digite um número inteiro '))
escolher = str(input('Escolha entre 1-binário, 2-octual ou 3-hexadecimal '))

if escolher == '1':
    print(' O número {} em binário é {:b}'.format(num, num))
elif escolher == '3':
    print(f'O número {num} em hexadecimal é {num:x}')
elif escolher == '2':
    print(f'O número {num} em octual é {num:o}')
else:
    print('Você não digitou entre 1, 2 e 3')

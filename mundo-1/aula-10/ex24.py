# jogo da adivinhação, v.1.0

import random

valor = int(input('digite um número de 0 a 5 '))

num = (random.randint(0, 5))

# if 0 <= valor <=5:
#    print('O valor está entre 0 e 5')
# else:
#    print('O valor não está entre 0 e 5')

if valor == num:
    print('Você acertou!')
else:
    print('Você errou... o número era {}'.format(num))

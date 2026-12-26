# Par ou Ímpar
from random import choice, randint

print('-=-='*5)
print('Jogar: Par ou Ímpar')
print('-=-='*5)

cont = 0

while True:
    valor = int(input('Digite um número: '))
    escolha = ' '
    valormaquina = randint (0, 10)
    soma = valormaquina + valor

    while escolha not in 'PI':
        escolha = str(input('Par ou Ímpar [P/I]: ')).strip().upper()[0]
    
    print(f'Você jogou {valor} e o computador jogou {valormaquina}. O total é {soma}')

    if escolha == 'P':
        if soma % 2 == 0:
            print('Você venceu!')
            cont += 1
        else:
            print('Você perdeu...')
            break
    elif escolha == 'I':
        if soma % 2 != 0:
            print('Você venceu!')
            cont += 1
        else:
            print('Você perdeu...')
            break
    print('Vamos jogar novamente ')
print(f'Game over! Você venceu {cont} vezes')
from random import randint

#num = []
#jogador = 0
#cont = 0

#while jogador != num:
#    num = random.randint(1, 10)
#    jogador = int(input('Digite um valor de 1 a 10: '))
#    cont += 1
#    print(num)

#print(f'Parabéns! Você acertou em {cont} tentativas')

computador = randint (0, 10)
acertou = False
palpites = 0

while not acertou:
    jogador = int(input('Qual é seu palpite '))
    palpites += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... Tente mais uma vez.')
        elif jogador > computador:
            print('Menos...Tente mais uma vez')

print(f'Acertou! Você acertou com {palpites} palpites...')
# custa da viagem

viagem = float(input('Qual a distância da da sua viagem em km '))

if viagem <= 200:
    valor = viagem * 0.50

    print('Você pagará R${:.2f} de passagem'.format(valor))
else:
    valor2 = viagem * 0.45

    print('Você pagará R${:.2f} de passagem'.format(valor2))
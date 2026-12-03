# Radar eletrônico

vel = float(input('Digite a velocidade do carro '))

if vel <= 80:
    print('Sua velocidade está adequada, obrigado por dirigir em segurança!')
else:
    excedente = vel - 80
    valor = excedente * 7

    print(' Você excedeu o limite de velocidade! Deverá pagar multa de R${:.2f}'.format(valor))
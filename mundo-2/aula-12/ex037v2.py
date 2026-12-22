from datetime import date

atual = date.today().year
nasc = int(input('Ano de nascimento '))
idade = atual - nasc

if idade == 9:
    print('Você é um nadador mirim')

elif idade <= 14:
    print('Você é um nadador infantil')

elif idade <= 19:
    print('Você é um nadador junior')

elif idade == 20:
    print('Você é um nadador é sênior')

else:
    print ('Você é um nadador master')

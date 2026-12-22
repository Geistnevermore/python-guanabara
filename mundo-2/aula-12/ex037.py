# Classificação de atletas

ano_nascimento = int(input('Digite o ano que você nasceu '))

idade = 2026 - ano_nascimento

if idade == 9:
    print('Você é um nadador mirim')

elif idade <= 14:
    print('Você é um nadador infantil')

elif idade <= 19:
    print('Você é um nadador junior')

elif idade == 20:
    print('Você é um nadador é sênior')

elif idade > 20:
    print ('Você é um nadador master')

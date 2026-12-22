# Alistamento militar

ano_nascimento = int(input('Digite seu ano de nascimento '))

idade_alistamento = 2026 - ano_nascimento

if idade_alistamento > 18:
    print('Seu tempo de alistamento passou')
elif idade_alistamento < 18:
    anos = idade_alistamento - 18 
    print(f'Faltam {anos} anos para você se alistar')
    print('Você irá se alistar em {}')
elif idade_alistamento == 18:
    print('Você já pode se alistar!')
else:
    print('Você não digitou nada compatível...')


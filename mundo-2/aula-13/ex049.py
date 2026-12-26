# maioridade

from datetime import date

atual = date.today().year
for c in range (1, 8):
    ano = int(input('Em que ano você nasceu: '))

    idade = atual - ano

    if idade >= 18:
        print('Atingiu a maioridade')
    else:
        print('Você ainda não atingiu a maioridade')

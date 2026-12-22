# Jokenpô
import random

jogador = str(input('Pedra, papel ou tesoura... ').strip().lower())

npc = ['pedra', 'papel', 'tesoura']
jogada = random.choice(npc)

print(f'Você jogou {jogador}! NPC jogou {jogada}!')

if jogador == jogada:
    print('Empate!')

elif jogador == 'tesoura' and jogada == 'papel':
    print('Você venceu!')

elif jogador == 'papel' and jogada =='pedra' :
    print('Você venceu!')

elif jogador == 'pedra' and jogada == 'tesoura':
    print('Você venceu!')

else:
    print('Você perdeu!')
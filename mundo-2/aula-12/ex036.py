# média de um aluno

nota1 = float(input('Digite sua primeira nota '))
nota2 = float(input('Digite sua segunda nota '))

media = (nota1 + nota2) / 2

if media >= 7:
    print('Você foi aprovado!')

elif media >= 5 <= 6.9:
    print('Você está de recuperação!')

elif media < 5:
    print('Você está reprovado!')
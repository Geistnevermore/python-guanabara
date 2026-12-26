# analisador completo 

somaidade = 0
medialidade = 0
maioridadeH = 0
nomevelho = ''
mulher20 = 0

for p in range(1, 5):
    print(f'----- {p} PESSOA ----- ')
    nome = str(input('Nome: '.strip()))
    idade = int(input('idade: '))
    sexo = str(input('Sexo [M/F]'.strip()))
    somaidade += idade
    if p == 1 and sexo in 'Mm':
        maioridadeH = idade
        nomevelho = nome
    if sexo in 'Mm' and idade > maioridadeH:
        maioridadeH = idade
        nomevelho = nome
    if sexo in 'Ff' and idade < 20:
        mulher20 += 1

medialidade = somaidade / 4
print(f'A média de idade do grupo é de {medialidade} anos')
print(f'O homem mais velho tem {maioridadeH} e se chama {nomevelho}')

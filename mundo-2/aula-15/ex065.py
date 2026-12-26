# Análise de grupos

texto = 'CADASTRE UMA PESSOA'
largura = len('-=-='*10)

print('-=-='*10)
print(texto.center(largura))
print('-=-='*10)

maiores = 0
homens = 0
mulheres = 0
mulher_menosde_20 = 0
total = 0 

while True:
    idade = int(input('Idade: '))
    sexo = ' '
    while sexo not in 'fm':
        sexo = str(input('Sexo [F/M]: ')).strip().lower()[0]
        print('-=-='*10)
    
    total += 1

    if idade >= 18:
        maiores += 1
    if sexo == 'm':
        homens += 1
    if sexo == 'f':
        mulheres += 1
        if idade < 20:
            mulher_menosde_20 += 1

    resp = ' '
    while resp not in 'sn':
        resp = str(input('Digite [S/N] para continuar ou parar: ')).strip().lower()[0]
    print('-=-='*10)

    if resp == 'n':
        break

if total == 1:
        if sexo == 'f':
             sexo = 'feminino'
        elif sexo == 'm':
             sexo = 'masculino'

        print(f'Existe apenas 1 pessoa no total. sexo: {sexo} e idade: {idade}')
else:
        print(f'Existem {total} pessoas no total. {homens} são homens e são {mulheres}. Existem {mulher_menosde_20} mulheres com menos de vinte anos.')
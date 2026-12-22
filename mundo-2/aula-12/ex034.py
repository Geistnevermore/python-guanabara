# Comparando números 

num = int(input('Escreva um número '))
num2 = int(input('Escreva um número '))

if num > num2:
    print(f'O primeiro valor {num}, é maior que {num2}')
elif num < num2:
    print(f'O segundo valor, {num2} é maior que {num}')

else:
    print(f'Os dois números inseridos são iguais')

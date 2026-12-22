# índice de massa corporal

altura = float(input('Digite a sua altura '))
peso = float(input('Digite a seu peso '))

imc = (peso / (altura * altura))

if imc <= 18.5:
    print('Você está abaixo do peso ideal')

elif 25 <= imc < 25:
    print('Você está no peso ideal')

elif 25 <= imc < 30:
    print('Você está sobreopeso')

elif 30 <= imc < 40:
    print('Você está obeso')

else:
    print('Você está com obesidade mórbida')
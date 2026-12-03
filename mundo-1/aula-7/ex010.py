# conversor de temperatura

celsius = float(input('Digite a temperatura em graus celsius '))

conversao1 = (celsius*1.8) + 32
conversao2 = celsius + 273.15

print('o valor em Fahrenheit (°F), é {} . O valor em kelvin (K) é {}'.format( conversao1, conversao2))
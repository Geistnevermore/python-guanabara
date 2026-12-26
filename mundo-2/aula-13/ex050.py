# palíndromo

texto = str(input('Verifique se o texto é um palíndromo: ').lower().replace(" ", ""))
invertido = ""

for c in range (len(texto) -1, -1, -1):
    invertido += texto[c]
if texto == invertido:
    print('É um palíndromo')
else:
    print('Não é um palíndromo')
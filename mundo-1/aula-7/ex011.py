# exercicio de aluguel de carros

dias = int(input('Quantidade de dias que o carro foi alugado: '))
km_percorridos = float(input('Quantidade de kilometros percorridos: '))

valor_dias = dias * 60
valor_km = km_percorridos * 0.15

print('O valor a pagar é R${:.2f}'.format(valor_dias + valor_km))
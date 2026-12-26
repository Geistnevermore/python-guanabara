# estatística de produtos

total = 0
cont = 0
cont2 = 0
maior = menor = 0
menor_prod = ' '

while True:
    produto = (str(input('Digite o nome do produto: ')))
    preco = (int(input('Digite o preço do produto: ')))

    cont2 += 1
    total += preco

    if cont2 == 1:
        maior = menor = preco
        menor_prod = produto
    else:
        if preco > maior:
            maior = preco
        if preco < menor:
            menor = preco
            menor_prod = produto

    resp = (str(input('Digite [s] para continuar e [n] para descontinuar: '))).lower().strip()[0]

    if preco >= 1000:
        cont += 1

    if resp == 'n':
        break

print(f'A soma dos produtos é: {total}')
print(f'O maior valor é: {maior}')
print(f'O menor valor é: {menor}')
print(f'produtos que custam mais de 1000: {cont}')
print(f'O produto mais barato é: {menor_prod}')
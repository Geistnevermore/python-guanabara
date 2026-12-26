# maior e menor valores

resp = 'S'
soma = quant = media = 0
maior = menor = 0

while resp in 'Ss':
    num = int(input('Digite um número: '))
    soma += num
    quant += 1

    if quant == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    resp = str(input('Você deseja continuar [S/N]')).upper().strip()[0]

media = soma / quant

print(f'A soma entre os {quant} números é igual a {soma}. O maior entre eles é {maior} e o menor é {menor}')
print('Acabou')
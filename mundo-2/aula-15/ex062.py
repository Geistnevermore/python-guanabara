# Vários números com FLAG

soma = cont = 0
while True:
    num = int(input('Digite um valor para somar. Digite [999] para parar. '))

    if num == 999:
        break
    soma += num
    cont += 1
print(f'A soma dos valores {cont} digitados é {soma}')

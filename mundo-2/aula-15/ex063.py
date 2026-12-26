# Tabuadav3

while True:
    valor = int(input('Digite um valor para saber a tabuada: '))

    cont = 0

    while cont < 10:
        cont += 1
        print(f'{valor:2} x {cont:2} = {valor*cont:2}')
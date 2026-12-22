# formar triãngulos e tipos de triãngulos

ladoa = float(input('Digite o valor do lado a '))
ladob = float(input('Digite o valor do lado b '))
ladoc = float(input('Digite o valor do lado c '))

if (ladoa + ladob > ladoc) and (ladoa + ladoc > ladob) and (ladob + ladoc > ladoa):
    print('Forma um triângulo')
    if ladoa == ladob == ladoc:
        print('É um triângulo equilátero')

    elif ladoa != ladob == ladoc:
      print('É um triângulo isósceles')

    elif ladoa != ladob != ladoc != ladoa:
      print('É um triângulo escaleno')

else:
    print('Não forma um triângulo')

# dentro desse código possui um erro de lógica!! 
ladoa = float(input('Digite o valor do lado a'))
ladob = float(input('Digite o valor do lado b '))
ladoc = float(input('Digite o valor do lado c'))

if ladoa < ladob + ladoc and ladob < ladoa + ladoc and ladoc < ladoa + ladob:
    print('Os segmentos acima podem formar um triângulo')
    if ladoa == ladob == ladoc:
        print('Quilátero')
    elif ladoa != ladob != ladoc != ladoa:
        print('Escaleno')
    else:
        print('isósceles')
else: 
    print('Os segementos não podem formar um triângulo')
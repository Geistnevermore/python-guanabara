# mostrar o dobro, o triplo e a raiz quadrada de um número

num = int(input('Digite um número '))

dobro = num * 2
triplo = num * 3
raiz_qua = num ** 0.5

print('O dobro de {}, é {}.\nO triplo é de {}.\nE a raiz quadrada de {}, é {}\n'.format(num, dobro, triplo, num, raiz_qua))

# ou

num = int(input('Digite um número '))

print('O dobro de {}, é {}.\nO triplo é de {}.\nE a raiz quadrada de {}, é {}\n'.format(num, (num*2), (num*3), num, pow(num, (1/2))))

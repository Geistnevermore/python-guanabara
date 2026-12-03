# ler e separar digitos

num = str(input('Digite um número '))

num2 = num.replace("", " ")
num3 = num2.split()

print('A unidade é {}, a dezena é {}, a centena é {} e a unidade de milhar é {}'.format(num3[0], num3[1], num3[2], num3[3]))
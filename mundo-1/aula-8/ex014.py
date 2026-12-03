# mostrar o seno, cosseno e tangente de um ângulo 

import math

angulo = float(input('Digite o angulo: '))

radianos = math.radians(angulo)

seno = math.sin(radianos)
coss = math.cos(radianos)
tang = math.tan(radianos)

print('O seno de {} é {:.2f}, o cosseno é {:.2f} e a tangente é {:.2f}'.format(angulo, seno, coss, tang))
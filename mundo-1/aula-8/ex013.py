# calcular a hipotenusa

import math

cateto_adj = int(input('Digite o valor do cateto adjacente '))
cateto_apst = int(input('Digite o valor do cateto oposto '))

print('O valor da hipotenusa é {:.0f}'.format(math.hypot(cateto_apst, cateto_adj), math))

# é possível calcular manualmente com:
# (cateto_opst ** 2 + cateto_adj ** 2) ** (1/2)
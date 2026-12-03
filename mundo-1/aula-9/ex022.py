#  corrência de uma str

frase = str(input('Digite uma frase '))

frase_minus = frase.lower()

print('A letra "a", aparece {} vezes'.format(frase_minus.count('a')))

print('Ela aparece na posição {}, pela primeira vez'.format(frase_minus.find('o') + 1))

print('Ela aparece na posição {}, pela primeira vez'.format(frase_minus.rfind('o') + 1))

#rfind faz a busca da direita para a esquerda
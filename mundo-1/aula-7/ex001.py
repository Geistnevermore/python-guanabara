# antecessor e sucessor

num = int(input('digite um número para saber seu sucessor e antecessor '))

num_sucessor = num + 1
num_antecessor = num - 1

print ('O sucessor de {} é {}. O antesecessor é {}'.format(num, num_sucessor, num_antecessor))

# ou 

num = int(input('digite um número para saber seu sucessor e antecessor '))

print ('O sucessor de {} é {}. O antesecessor é {}'.format(num, (num_sucessor + 1), (num_antecessor - 1)))

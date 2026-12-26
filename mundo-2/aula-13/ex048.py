# números primos

num = int(input('Digite um número '))

for c in range (1, num + 1):
    for d in range(2, c):
        if c % d == 0:
            break
    else:
        print(c)
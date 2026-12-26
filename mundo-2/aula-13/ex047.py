# progressão aritmética

prim_termo = float(input('Digite o primeiro termo '))
razao = float(input('Digite a razão '))

for c in range(1, 11):
    termos = prim_termo + ( c - 1) * razao

    print(f'{termos}')
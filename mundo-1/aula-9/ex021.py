# procurando um nome especifico no nome de uma pessoa.

nome = str(input('Digite seu nome completo '))

nome_minus = nome.lower()
resposta = ['não tem', 'tem'] 
sim = (nome_minus.find('silva') != -1)

print('Seu nome {} Silva!'.format(resposta[sim]))
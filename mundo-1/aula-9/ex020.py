# ler o nome de uma cidade é dizer se tem a palavra santo no nome dela

nome_cidade = str(input('Digite o nome da cidade '))

minus = nome_cidade.lower()
separar = minus.split()

#colocar as respostas que aparecem
resposta = ['não tem', 'tem']
sim = (separar[0].find('santos') != -1)

#caso seja true a resposta indicarar se tem ou não tem
print('Sua cidade {} Santos como primeiro nome'.format(resposta[sim]))
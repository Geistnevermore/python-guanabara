# pintar uma parede

largura = float(input('Digite a largura da sua parede em metros'))

altura = float(input('Digite a altura de sua parede em metros'))

tinta = (altura*largura)/2

print('Você precisará de pelo menos {} litros de tinta'.format(tinta))
# gerenciador de pagamentos

preco_basico = float(input('Digite o preço do produto R$'))
condicao_pag = str(input('À vista ou parcelado ').lower())
escolha = str(input('Forma de pagamento: dinheiro, cheque ou cartão ').lower())
parcelas = str(input('Parcelas: 2, 3 ou nenhuma ').lower())

desc_cheque_dinheiro = preco_basico - (preco_basico * 0.10)
desc_cartao = preco_basico - (preco_basico * 0.05)

parcela2 = preco_basico / 2

juros = preco_basico + (preco_basico * 0.20)
parcela3 = juros / 3

if condicao_pag == 'à vista' and parcelas == 'nenhuma' and escolha in ('dinheiro','cheque'):
    print(f'Você recebera um desconto de dez porcento, ficando com o valor de R${desc_cheque_dinheiro:.2f}')

elif condicao_pag == 'à vista' and parcelas == 'nenhuma' and escolha == 'cartão':
    print(f'Você recebera um desconto de cinco porcento, ficando com o valor de R${desc_cartao:.2f}')

elif condicao_pag == 'parcelado' and escolha == 'cartão' and parcelas == '2':
    print(f'Você pagará duas parcelas de R${parcela2:.2f}')

elif condicao_pag == 'parcelado' and escolha == 'cartão' and parcelas == '3':
    print(f'Sua parcela será de R${parcela3:.2f} com 20 porcento de juros, com o valor final de {juros:.2f} na compra')

else:
    print('Ocorreu um erro')
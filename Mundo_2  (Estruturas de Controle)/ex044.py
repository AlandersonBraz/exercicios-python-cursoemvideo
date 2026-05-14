compras = float(input('Preço das compras? R$ '))
print('''Qual será a forma de pagamento? 
[ 1 ] À vista dinheiro/cheque;
[ 2 ] À vista no cartão;
[ 3 ] Parc. 2x no cartão;
[ 4 ] Parc. 3x ou mais no cartão. ''')

opcao = int(input('Qual é a opção? '))

op1 = compras - (compras * 10 / 100)
op2 = compras - (compras * 5  / 100)
op3 = (compras / 2   )
op4 = compras + (compras * 20 / 100)

if opcao == 1:
    print(f'Sua compra de {compras:.2f} reais, vai custar {op1:.2f}, no final.')
elif opcao == 2:
    print(f'Sua compra de {compras:.2f} reais, vai custar {op2:.2f}, no final.')
elif opcao == 3:
    print(f'Sua compra será parcelada em 2x de R${op3:.2f} reais sem juros.')
    print(f'Sua compra de {compras:.2f} reais, vai custar {compras:.2f}, no final.')
elif opcao == 4:
    parcela = int(input('Quantas parcelas? '))
    numpar = (op4 / parcela)
    print(f'Sua compra será parcelada em {parcela}x de {numpar:.2f}, com juros.\nSua compra de {compras:.2f} reais, vai custar {op4:.2f}, no final.')
else:
    print('\033[1;31mOPÇÃO DE PAGAMENTO INVÁLIDA, TENTE NOVAMENTE!\033[m')

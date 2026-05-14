sf = float(input(' \n Qual é o salário do funcionário? R$'))

pa = sf + (sf * 15 / 100 )

print (' \n Um funcionário que ganhava R${:.2f}, com 15% de aumento, passa a receber R${:.2f}.'.format(sf, pa ))

input ( )

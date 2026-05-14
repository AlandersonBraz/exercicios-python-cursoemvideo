print( '  --------' + 'Real em Dólar' + '--' *4 )

d = float(input('\n Qual é a atual cotação do dólar? '))

r = float(input('Quantos reais você gostaria de converter? '))

c = r/d

print('\nSeu valor convertido será: {:.2f} US$.'.format(c))

input ( )
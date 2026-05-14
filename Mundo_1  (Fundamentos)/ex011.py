pp = float(input('Qual é o preço do produto? R$' ))

d = pp - (pp * 5 / 100)
s = pp * 5 / 100

print ('\nO produto que custava R${:.2f}, na promoção com desconto de 5% vai custar R${:.2f}'.format(pp, d))

print(f'\nO valor do desconto será de R${s:.2f}.')

input ( )
p = float(input('\n Qual o valor do produto que você quer identificar? R$'))

pd = p - (p * 10 / 100)
d = p * 10 / 100
pj = p + (p * 8 / 100)
j = p * 8 / 100
print('\n O valor do produto à vista com desconto de 10% sai por: R${:.2f} \n  O desconto é de R${:.2f}.'.format(pd, d, p))

print('\n O preço deste produto a prazo com acréscimo de 8% é de R${:.2f} \n  O acréscimo é de R${:.2f}.'.format(pj, j, p))

input ( )
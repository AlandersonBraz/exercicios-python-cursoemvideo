casa = float(input('Qual o valor da casa: R$'))
salario = float(input('Salário do comprador: R$'))
anos = int(input('Quantos anos de financiamento? '))
prestacao = casa / (anos * 12)
minimo = salario * 30 / 100
print('Para pagar uma casa de R${:.2f} em {} anos.\n A prestação será de R${:.2f}.'.format(casa, anos, prestacao))
if prestacao <= minimo:
    print('Empréstimo pode ser \033[1;4;32mCONCEDIDO\033[m!')
else:
    print('Infelizmente, empréstimo \033[1;4;31mNEGADO\033[m!')

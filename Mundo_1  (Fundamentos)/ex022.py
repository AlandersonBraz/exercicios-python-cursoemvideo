n = str ( input('Digite seu nome completo: '))
print('Analisando seu nome...')
m = n.upper()
mi = n.lower()
tn = n.__len__() - n.count(' ')
pn = n.split()#[0]
#pnl = n.find(' ')
print (f'Seu nome em maiúsculas: {m}')

print (f'Seu nome em minúsculas: {mi}')

print (f'Seu nome tem ao todo {tn} letras.')

#print(f'Seu primeiro nome é {pn } e ele tem {pnl} letras.' )

print('Seu primeiro nome é {} e ele tem {} letras.'.format(pn[0], len(pn[0])))

input ( )
n = str (input('Digite seu nome completo: ')).strip()

r = n.split()

print ('Muito prazer em te conhecer!')

print ('Seu primeiro nome é {}.'.format(r[0]))

print ('Seu último nome é {}.'.format(r[len(r)-1]))


input ( )

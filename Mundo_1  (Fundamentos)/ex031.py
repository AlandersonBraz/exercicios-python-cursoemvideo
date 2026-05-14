dv = float ( input ('Qual é a distância da sua viagem? '))

print (f'Você está prestes a começar uma viagem de {dv}Km.')

if dv <= 200:
    p = dv * 0.50

else:
    p = dv * 0.45

print('E o preço da sua passagem será de {:.2f} '.format(p))

input ( )
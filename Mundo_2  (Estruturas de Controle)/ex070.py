print('--'*11)
print('  LOJA SUPER BARATÃO')
print('--'*11)
tot=m1000=mb=0
mp = None
while True:
    p = input('Nome do produto: ')
    pre = float(input('Preço: '))
    tot += pre
    if pre >1000:
        m1000 +=1
    if mp is None or pre < mp:
        mp = pre
        mb = p
    r = ' '
    while r not in 'SN':
        r = input('Quer continuar? [S/N] ').strip().upper()[0]
    if r == 'N':
        break
print('{:-^40}'.format('FIM DO PROGRAMA'))
print(f'O total da compra foi R${tot:.2f}')
print(f'Temos {m1000} produto{"s" if m1000 !=1 else ""} custando mais de R$1000.00')
print(f'O produto mais barato foi {mb.lower()} que custa R${mp:.2f}')

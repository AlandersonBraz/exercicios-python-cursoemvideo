print('Gerador de PA')
print('-=' * 10 )
prim = int(input('Primeiro termo: '))
raz = int(input('Razão: '))
termo = prim
cont = 1
while cont <= 10:
    print(f'{termo} ¬ ', end='')
    termo += raz
    cont += 1
print('FIM')

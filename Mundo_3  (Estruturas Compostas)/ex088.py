from random import randint
from time import sleep
lista = list()
jogos = list()
print('-=' * 30)
print(f'{"JOGA NA MEGA SENA":^40}')
print('-=' * 30)
q = int(input('Quantos jogos deseja gerar: '))
tot = 1
while tot <= q:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print(f'-=' * 3, f'SORTEANDO {q} JOGOS', '-=' * 3)
for i, l in enumerate(jogos):
    lf = ', '.join(f'{num:02}' for num in l)
    print(f'Jogo {i+1}: [{lf}]')
    sleep(1)

print('-=' * 5, f'BOA SORTE!', '-=' * 5)

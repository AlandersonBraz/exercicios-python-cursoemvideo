from random import randint

n = (randint (0, 10), randint(0, 10), randint(0, 10),
     randint(0, 10), randint(0, 10))

print(f'Números sorteados: {n}')

print(f'Menor valor: {min(n)}')

print(f'Maior valor: {max(n)}')


from random import randint

n = (randint(0, 10), randint(0, 10), randint(0, 10),
     randint(0, 10), randint(0, 10))

print('Números sorteados: ', end='')
for numero in n:
    print(f'{numero} ', end='')

print(f'\nMenor valor: {min(n)}')
print(f'Maior valor: {max(n)}')

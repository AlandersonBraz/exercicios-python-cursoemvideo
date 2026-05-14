from random import randint
v = 0
print('-=' * 13)
print('VAMOS JOGAR PARA OU ÍMPAR')
print('-=' * 13)
while True:
    j = int(input('Digite um valor: '))
    pc = randint(0, 10)
    tot = j + pc
    t = input('Par ou Ímpar? [P/I] ').strip().upper()
    print('-' * 52)
    print(f'Você jogou {j} e o computador {pc}. Total de {tot}', end='')
    print(' DEU PAR' if tot % 2 == 0 else ' DEU ÍMPAR')
    print('-' * 52)
    if (t == 'P' and tot % 2 == 0) or (t == 'I' and tot % 2 != 0):
        print('Você VENCEU! \nVamos jogar novamente...')
        v +=1
    else:
        print('Você PERDEU!')
        break
print('-=' * 15)
print(f'GAME OVER! Você venceu {v} vezes.')

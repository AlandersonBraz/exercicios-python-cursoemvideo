from random import randint
from time import sleep
while True:
    itens = ('Pedra', 'Papel', 'Tesoura')
    pc = randint(0, 2)

    print('''Suas opções:
    [ 0 ] PEDRA
    [ 1 ] PAPEL
    [ 2 ] TESOURA''')

    try:
        player = int(input('Qual é a sua jogada? '))
        if player not in [0, 1, 2]:
            raise ValueError

        print('JO')
        sleep(1)
        print('   KEN')
        sleep(1)
        print('       PÔ !!!')
        sleep(1)

        print('-=' * 13)
        print(f'Computador Jogou: {itens[pc]}.')
        print(f'Você Jogou: {itens[player]}.')
        print('-=' * 13)

        # Regras do jogo
        if pc == player:
            print('EMPATE!')
        elif (player == 0 and pc == 2) or (player == 1 and pc == 0) or (player == 2 and pc == 1):
            print('Você venceu!')
        else:
            print('Computador venceu!')
    except ValueError:
        print('JOGADA INVÁLIDA! Escolha: 0, 1 ou 2.')
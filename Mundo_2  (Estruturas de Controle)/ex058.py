from random import randint

comp = randint (0, 10)
print('Sou o seu computador... Acabei de pensar em um número entre 0 e 10. \n Será que você consegue adivinhar qual foi? ')
acertou = False
palpites = 0
while not acertou:
    player = int(input('Qual é o seu palpite? '))
    palpites += 1
    if player == comp:
        acertou = True
    else:
        if player < comp:
            print('Que pena mas foi um número maior, tenta de novo!')
        elif player > comp:
            print('Acho que estou pensando em menos que isso. Mais uma vez!')
print(f'Acertou depois de {palpites} tentativas!\n     \033[32mPARABÉNS!')

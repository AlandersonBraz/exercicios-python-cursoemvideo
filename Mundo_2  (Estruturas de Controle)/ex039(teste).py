from datetime import date

while True:

    atual = date.today().year

    sexo = input('Qual é o seu sexo? (M/F): ').strip().upper()

    if sexo == 'M':
       try:
            ano = int(input('Ano de nascimento? '))
            idade = atual - ano
            print('Quem nasceu em {}, tem {} anos em {}.'.format(ano, idade, atual))

            if idade == 18:
                print('Você tem que se alistar, \033[4;31mIMEDIATAMENTE\033[m!')

            elif idade < 18:
                saldo = 18 - idade
                print(f'Ainda falta{'m' if saldo > 1 else ''} {saldo} ano{'s' if saldo > 1 else ''} para o alistamento!')
                ano2 = atual + saldo
                print('Seu alistamento será em {}.'.format(ano2))

            else:
                saldo2 = idade - 18
                print(f'Você já deveria ter se alistado há, {saldo2} ano{'s' if saldo2 > 1 else ''} atrás!')
                ano3 = atual - saldo2
                print('Seu alistamento foi em {}.'.format(ano3))
       except ValueError:
                print('\033[1;31mEntrada inválida! Digite um ano válido.\033[m')

    elif sexo == 'F':
        print('Você não faz parte do alistamento militar obrigatório!')

    else:
        print('\033[1;31mOPÇÃO INCORRETA!\033[m \nDigite: \n[M] para masculino.\n[F] para feminino.')

    repetir = input('Deseja reiniciar o programa? S/N: ').strip().upper()
    if repetir != 'S':
        print('\033[1;4;33mEncerrando o programa...\033[m')
        break
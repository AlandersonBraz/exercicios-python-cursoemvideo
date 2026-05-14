from datetime import date

atual = date.today().year

ano = int(input('Ano de nascimento: '))

idade = atual - ano

print('Quem nasceu em {}, tem {} anos em {}.'.format(ano, idade, atual))

if idade == 18:
    print('Você tem que se alistar, \033[4mIMEDIATAMENTE\033[m!')
elif idade < 18:
    saldo = 18 - idade
    print('Ainda faltam {} ano, para o alistamento!'.format(saldo))
    ano2 = atual + saldo
    print('Seu alistamento será em {}.'.format(ano2))
else:
    saldo2 = idade - 18
    print('Você já deveria ter se alistado há, {} ano(s) atrás!'.format(saldo2))
    ano3 = atual - saldo2
    print('Seu alistamento foi em {}.'.format(ano3))
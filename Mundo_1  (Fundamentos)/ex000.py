"""    Cores do Terminal = {  Estilo;                        Texto;               Fundo}
                                0 Sem estilo                   30 (Preto)          40      Branco
                                1 Negrito                      31                  41      Vermelho
                                4 Sublinhado                   32                  42      Verde
                                7 Inverter                     33                  43      Amarelo
                                                               34                  44      Azul
                                                               35                  45      Magenta
                  Padrão ANSI                                  36                  46      Ciano
                                                               37                  47      Cinza          """


# CÓDIGO 01
print('\033[4;37;40mTeste de cores padrão ANSI, aceito pelo Python.\033[m')


# CÓDIGO 02
exemplo = 'teste'
print('Segundo {}{}{} de cores padrão ANSI, aceito pelo Python.'.format('\033[1;30;45m', exemplo, '\033[m'))


# CÓDIGO 03
cores = {'limpa':'\033[m',
         'azul':'\033[34m',
         'amarelo':'\033[33m',
         'verde':'\033[32m'}

exemplo3 = 'teste'

print('Terceiro {}{}{} de cores padrão ANSI, aceito pelo Python.'.format(cores['azul'],exemplo3,cores['limpa']))


input()
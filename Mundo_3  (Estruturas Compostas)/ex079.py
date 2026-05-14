valores = [] # list()

while True:
    n = int(input('Digite um valor: '))
    if n not in valores:
        valores.append(n)
        print('Valor adicionado com sucesso...')
    else:
        print('Valor duplicado! Não vou adicionar...')
    r = input('Quer continuar? [S/N] ').strip().upper()
    if r == 'N':
        break
print('-=' * 25)
print(f'Você digitou os valores {sorted(valores)}')

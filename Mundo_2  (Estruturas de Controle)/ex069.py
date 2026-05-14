m18 = h = mm20 = 0
while True:
    print('--' * 11)
    print('CADASTRE UMA PESSOA')
    print('--' * 11)
    i = int(input('Idade: '))
    s = ' '
    while s not in 'MF':
        s = input('Sexo: [M/F] ').strip().upper()[0]
    if i > 18:
        m18 += 1
    if s == 'M':
        h += 1
    elif s == 'F' and i < 20:
        mm20 += 1
    print('--' * 11)
    c = ' '
    while c not in 'SN':
        c = input('Quer continuar? [S/N] ').strip().upper()[0]
    if c == 'N':
        break
print('--' * 22)
print(f'Total de pessoas com mais de 18 anos: {m18}')
print(f'Ao todo temos {h} homens cadastrados.')
print(f'E temos {mm20} mulheres com menos de 20 anos.')

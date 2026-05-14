lista = []
while True:
    lista.append(int(input('Digite um valor: ')))
    r = input('Quer continuar? [S/N] ').strip().upper()[0]
    if r == 'N':
        break
print('-=' * 30)
print(f'Você digitou {len(lista)} elementos.')
lista.sort(reverse=True)
print(f'Os valores em ordem decrescente {lista}')
if 5 in lista:
    print('O valor 5, faz parte da lista!')
else:
    print('O valor 5, não faz parte da lista!')

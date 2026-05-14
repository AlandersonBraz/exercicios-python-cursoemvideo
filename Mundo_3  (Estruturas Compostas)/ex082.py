lista = []
while True:
    lista.append(int(input('Digite um valor: ')))
    c = str(input('Quer continuar?[S/N] ')).strip().upper()[0]
    if c == 'N':
        break
pares = []
impares = []
for n in lista:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)
print('-=' * 30)
print(f'A lista completa é {lista}')
print(f'A lista de pares é {pares}')
print(f'A lista de impares é {impares}')

numeros = (int(input('Digite um número: ')),
           int(input('Digite outro número: ')),
           int(input('Mais um: ')),
           int(input('O último: ')))

print(f'Você digitou os valores {numeros}')

print(f'A) O valor 9 apareceu {numeros.count(9)} vezes.')
if 3 in numeros:

    print(f'B) O valor 3 apareceu na {numeros.index(3)+1}ª posição.')
else:

    print('B) O valor 3 não foi digitado em nenhuma posição.')
print('C) Os valores pares digitados foram: ', end='')
for n in numeros:
    if n % 2 == 0:
        print(n, end=' ')

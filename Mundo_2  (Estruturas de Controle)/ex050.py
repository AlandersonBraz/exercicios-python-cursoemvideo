soma = 0
cont = 0

for c in range(1, 7):
    try:
        num = int(input(f'Digite o {c}º valor: '))
        if num % 2 == 0:
            soma += num
            cont += 1
    except ValueError:
        print('\033[1;4;31mDIGITE UM NÚMERO INTEIRO VÁLIDO!\033[m')

if cont == 0:
    print('Não existem números PARES, não existe SOMA entre eles!')

elif cont == 1:
    print(f'Você informou apenas 1 número PAR que foi o {soma} e não é possível somá-lo com mais ninguém.')

else:
    print(f'Você informou {cont} números PARES, e a soma entre eles foi {soma}.')

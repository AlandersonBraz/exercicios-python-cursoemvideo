resp = 'S'
soma = quant = media = maior = menor = 0
while resp in 'Ss':
    num = int(input('Digite um número: '))
    soma += num
    quant += 1
    if quant == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num
    resp = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
media = soma / quant
print(f'Você digitou {quant} números e a média foi {media:.2f}')
print(f'O maior valor foi {maior} e o menor foi {menor}.')


"""soma = cont = 0
maior = menor = None
while True:
    n = int(input('Digite um número: '))
    soma += n
    cont += 1
    if maior is None or n > maior:
        maior = n
    if menor is None or n < menor:
        menor = n

    c = str(input('Quer continuar? [S/N] ')).lower().strip()
    if c == 'n':
        break
media = soma / cont
print(f'Você digitou {cont} números e a média foi {media:.2f}.')
print(f'O maior valor foi {maior} e o menor foi {menor}.') """

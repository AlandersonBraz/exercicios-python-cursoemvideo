valores = [] # list()

for v in range(5):

    valores.append(int(input(f'Digite um valor para a posição {v}: ')))

maior = max(valores)
menor = min(valores)

print("=-" * 30)

print(f'Voce digitou os valores {valores}')

print(f'O maior valor digitado foi {maior} nas posições ', end='')
for p, v in enumerate(valores):
    if v == maior:
        print(f'{p}... ', end='')

print()

print(f'O menor valor digitado foi {menor} nas posições ', end='')
for p, v in enumerate(valores):
    if v == menor:
        print(f'{p}... ', end='')


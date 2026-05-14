soma = n = cont = 0
while True:
    n = int(input('Digite um número [999 para parar]: '))
    if n == 999:
        break
    soma += n
    cont += 1
print(f'Você digitou {cont} número{'s' if cont > 1 else ''} e a soma entre ele{'s' if cont > 1 else ''} foi {soma}.')

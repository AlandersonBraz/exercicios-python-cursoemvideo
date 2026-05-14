while True:
    t = int(input('Quer ver a tabuada de qual valor? '))
    if t < 0:
        print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')
        break
    print('--' * 20)
    for v in range (1, 11):
        print(f'{t:15} x {v:2} = {t * v}')
    print('--' * 20)

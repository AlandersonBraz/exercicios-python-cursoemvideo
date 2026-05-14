palavras = ('APRENDER', 'PROGRAMAR', 'LINGUAGEM','PYTHON',
            'CURSO', 'GRATIS', 'ESTUDAR', 'PRATICAR',
            'TRABALHAR', 'MERCADO', 'PROGRAMADOR', 'FUTURO')

for p in palavras:

    print(f'\nNa palavra {p.upper()} temos as vogais: ', end='')

    for letra in p:

        if letra.lower() in 'aeiou':

            print(letra, end=' ')

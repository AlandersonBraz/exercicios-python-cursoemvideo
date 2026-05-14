def aumentar(preco = 0.0, taxa = 0, formato = False):
    """
    Calcula o aumento de um determinado preço,
    retornando o resultado com ou sem formatação.
        preco: O preço que se quer reajustar.
        taxa: Qual é a porcentagem dou aumento.
        formato: Quer a saída formatada ou não?
        return: O valor reajustado, com ou sem formato.
    """
    res = preco + (preco * taxa/100)
    return res if not formato else moeda(res)


def diminuir(preco = 0.0, taxa = 0, formato = False):
    res = preco - (preco * taxa/100)
    return res if not formato else moeda(res)


def dobro(preco = 0.0, formato = False):
    res = preco * 2
    return res if not formato else moeda(res)


def metade(preco = 0.0, formato = False):
    res = preco / 2
    return res if not formato else moeda(res)


def moeda(preco = 0.0, sigla = 'R$'):
    return f'{sigla}{float(preco):.2f}'.replace('.', ',')


def resumo(preco = 0.0, taxa1 = 10, taxa2 = 5):

    print('-' * 30)
    print('RESUMO DO VALOR'.center(30))
    print('-' * 30)
    print(f'Preço analisado: \t{moeda(preco)}')
    print(f'Dobro do preço: \t{dobro(preco, True)}')
    print(f'Metade do preço: \t{metade(preco, True)}')
    print(f'{taxa1}% de aumento: \t{aumentar(preco, taxa1, True)}')
    print(f'{taxa2}% de redução: \t{diminuir(preco, taxa2, True)}')
    print('-' * 30)

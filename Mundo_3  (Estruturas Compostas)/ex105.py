def notas(*n, sit=False):
    """
    Função para analisar notas e situações de vários alunos.
        *n: Uma ou mais notas dos alunos.
        sit: valor opcional, indicando se deve ou não adcionar a situação.
        return: dicionário com várias informações sobre a situação da turma.
    """
    r = dict()
    r ['total'] = len(n)
    r ['maior'] = max(n)
    r ['menor'] = min (n)
    r ['média'] = sum(n)/len(n)

    if sit:
        if r['média'] >= 7:
            r['Situação'] = 'BOA'
        elif r['média'] >= 5:
            r['Situação'] = 'RAZOÁVEL'
        else:
            r['Situação'] = 'RUIM'
    return r

resp = notas(9.5, 9.5, 9.5, 10, 5.5, sit=True)

print(resp)
help(notas)

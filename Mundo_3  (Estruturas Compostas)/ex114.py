import urllib.request
import urllib.error

try:
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    req = urllib.request.Request('https://www.pudim.com.br', headers=headers)
    site = urllib.request.urlopen(req)

except urllib.error.URLError as erro:
    print('\033[31mO site Pudim não está acessível no momento.\033[m')
    print(f'Erro encontrado: {erro}')
else:
    print('\033[32mConsegui acessar o site Pudim com sucesso!\033[m')
    print(site.read())

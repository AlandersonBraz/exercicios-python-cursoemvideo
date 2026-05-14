num = int(input('Digite um número inteiro qualquer: '))
print('''Escolha uma das bases para conversão:
[1] Converter para \033[4;32mBINÁRIO\033[m
[2] Converter para \033[4;33mOCTAL\033[m
[3] Converter para \033[4;36mHEXADECIMAL\033[m''')
opcao = int(input('Sua opção: '))
if opcao == 1:
    print('{} convertido para \033[4;32mBINÁRIO\033[m é igual a {}:'.format(num, bin(num)[2:]))

elif opcao == 2:
    print('{} convertido para \033[4;33mOCTAL\033[m é igual a {}:'.format(num, oct(num)[2:]))

elif opcao == 3:
    print('{} convertido para \033[4;36mHEXADECIMAL\033[m é igual a {}:'.format(num, hex(num)[2:]))

else:
    print('\033[1;31mOpção inválida! Tente novamente!\033[m')

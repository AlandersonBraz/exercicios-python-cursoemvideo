def leiaint(msg):
    while True:
        entrada = str(input(msg))
        if entrada.isnumeric():
            valor = int(entrada)
            return valor
        else:
            print("\033[0;31mERRO! Digite um número inteiro válido!\033[m")


n = leiaint("Digite um número: ")
print(f"Você acabou de digitar o número {n}.")

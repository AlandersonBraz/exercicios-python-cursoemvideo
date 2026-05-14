print ('=' * 31)
print('      10 Termos de uma PA')
print ('=' * 31)
p1 = int(input('Primeiro termo: '))
r = int(input('Razão: '))
dt = p1 + (10 - 1) * r
for cont in range(p1, dt + r, r):
    print(cont, end =' ¬ ')
print('ACABOU!')

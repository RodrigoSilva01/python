from time import sleep
def contador(inicio, fim, passo):
    for c in range(inicio, fim, passo):
        print(c, end=' ', flush=True)
        sleep(0.2)
    print()


print('-' * 40)
print('contagem de 1 até 10 de 1 em 1'.center(40))
print('-' * 40)
contador(1, 11, 1) 
print('-' * 40)
print('contagem de 10 até 0 de 2 em 2'.center(40))
print('-' * 40)
contador(11, 0, -2)
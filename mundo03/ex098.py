from time import sleep


def escreva(texto):
    tam = max(60, len(texto) + 10)
    print('-' * tam)
    print(texto.center(tam))
    print('-' * tam)


def contador(inicio, fim, passo):
    if passo == 0:
        passo = 1

    if inicio < fim:
        fim = fim + 1
        passo = abs(passo)
    else:
        fim = fim - 1
        passo  = -abs(passo)

    for c in range(inicio, fim, passo):
        print(c, end=' ', flush=True)
        sleep(0.2)
    print()


escreva('Contagem de 1 até 10 de 1 em 1')
contador(1, 10, 1) 
escreva('Contagem de 10 até 0 de 2 em 2')
contador(10, 0, 2)

escreva('Contagem personalizada')
inicio = int(input('Início: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))
contador(inicio, fim, passo)

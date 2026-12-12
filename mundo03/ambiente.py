def dobra(lst):
    pos = 0
    while pos < len(lst):
        lst[pos] = lst[pos] * 2
        pos = pos + 1


valores = [2, 7, 4, 2, 8, 1]
dobra(valores)
print(valores)

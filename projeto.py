#titulo
print(f' contagem '.upper().center(60,'='))

#entrada
inicio = int(input('inicio: '))
fim = int(input('fim: '))

#saída
for i in range (inicio, fim+1):
    print(f'{i}', end='...')
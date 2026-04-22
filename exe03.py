'''
Faça um programa que receba dois números inteiros e gere os números inteiros que estão no intervalo compreendido por eles.
'''
valor_01 = int(input('Informe o valor 01: '))
valor_02 = int(input('Informe o valor 02: '))

if valor_01 > valor_02:
    for x in range(valor_02, valor_01 + 1):
        print(x, end = ' ')
elif valor_01 < valor_02:
    for x in range(valor_02, valor_01 -1, -1):
        print(x, end=' ')
else:
    print('Iguais!')
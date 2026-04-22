'''
Escreva um programa que imprima na tela a soma dos números ímpares entre 0 e 30 e a multiplicação dos números pares entre 1 e 30.
'''

par = 1
impar= 0

for x in range(1,31):
    if x % 2 == 0:
        par = par * x

    else:
        impar = impar + x

print('Multiplicação dos pares:', par)
print('Soma dos impares:', impar)
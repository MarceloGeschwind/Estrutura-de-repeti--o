#Imprimir os 10 primeiros numeros inteiros positivos

#RANGE --> (inicio[inclusivo], fim[exclusivo], incremento)

for x in range(1,11):
    #o parametro end, indica oq sera feito apos cada impressão.
    #o padrão do end, é pular uma linaha
    print(x, end=' ')

print()

#imprimir os valores multiplos de 3 entre 3 e 32

for x in range(3,33,3):
    print(x, end=' ')

print()

#imprimir todos os valores inteiros entre 40 e -10, sem quebra de linha

for x in range(40,-11,-1):
    print(x, end=' ')


#Crie um programa q capture a idade de 10 pessoas
#range --> com apenas um valor.
#começar do zero, vai ate o final -1, incremento de 1
print()

for x in range(10):
    x = int(input('Informe a idade: '))
    print(x)

#break = --> para a execução da estrutura de repetição
#Crie um programa que verifique os numeros entre 1 e 10
#E pare a execução caso encontrado valor 7

for x in range(1,11):
    if x == 7 :
        break
    print(x, end=' ')

print()

#continue --> pula para a proxima execução da estrutura de repetição
#break = --> para a execução da estrutura de repetição
#Crie um programa que verifique os numeros entre 1 e 10
#E pule a impressão casso o valor encontrado seja o valor 7

for x in range(1, 11):
    if x == 7:
        continue
    print(x, end=' ')

print()


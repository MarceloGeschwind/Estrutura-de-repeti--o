'''
Desenvolva um programa em python que leia o nome e a idade de 7 pessoas e mostre o nome da pessoa mais velha e o nome da pessoa mais nova.
'''

idade_mais_novo = 0
idade_mais_velho = 0

nome_mais_novo = ''
nome_mais_velho = ''

for x in range(7):
    nome = input('Qual seu nome: ')
    idade = int(input('Informe a idade: '))

    if x == 0:
        idade_mais_novo = idade
        idade_mais_velho = idade
        nome_mais_novo = nome
        nome_mais_novo = nome
        continue

    if idade> idade_mais_velho:
        idade_mais_velho = idade
        nome_mais_velho = nome

    if idade < idade_mais_velho:
        idade_mais_velho = idade
        nome_mais_novo = nome
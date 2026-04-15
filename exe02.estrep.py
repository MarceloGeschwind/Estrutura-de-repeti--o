'''
Escreva um programa que leia um número inteiro (variável CODIGO). Verificar se o código é igual a 1, igual a 2 ou igual a 3. Caso não seja, apresentar a 
mensagem “Código inválido”. Ao ser verificado o código e constatado que é um valor válido, o programa deve verificar cada código em separado para 
determinar seu valor por extenso, ou seja, apresentar a mensagem “um”, ”dois” ou “três” .O programa deve repetir até que o usuario digite o valor -1.
'''
for x in range(1, 11):
     x = int(input('Informe a codigo: '))
    if x == -1:
        break
    else:
        continue

 
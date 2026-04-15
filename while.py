#WHILE

#Estrutura de repetiçao que executa um trecho de codigo
#codigo ate que uma condição deixe de ser verdade.

#Criar um programa que imprima a idade de uma pessoa
# O program deve repetir ate q a idade informada seja -1

idade = 0
while idade != -1:
    idad = int(input('Informe a idade: '))
    print('Idade informada: ', idade)

#Criar um programa que imprima uma mensageminformada pelo usuario
# O programa deve imprimir as mensagens ate q seja informada a palavra sair


while x != 'sair':
    x = str(input('Informe a mensagem: '))
    print('Mensagem: ', x)
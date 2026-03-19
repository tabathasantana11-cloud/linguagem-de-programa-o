# Crie um programa que peça para o usuário digitar
# 3 notas de um aluno. Em seguida o programa deve 
# calcular a media e mostrar na tela o resultado e 
# se o aluno foi Aprovado ou Reprovado.

Nota_1 = int(input("!digite um valor para Nota_1: "))

Nota_2 = int(input("!digite um valor para Nota_2: "))

Nota_3 = int(input("!digite um valor para Nota 3: "))

media = (Nota_1 + Nota_2 + Nota_3) / 3

print("A media do aluno é: ", media)

if  media >= 7:
   print("Aluno é:  Aprovado!!")
else:
   print("Aluno é: Reprovado!")